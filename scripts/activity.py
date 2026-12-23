"""Refresh the profile README from public GitHub data."""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlencode

USER = "radys-s"
README = Path(__file__).resolve().parent.parent / "README.md"
COMMIT_QUERY = f"author:{USER} is:public"


def get(path: str) -> list[dict] | dict:
    request = urllib.request.Request(f"https://api.github.com{path}")
    request.add_header("Accept", "application/vnd.github+json")
    if token := os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def replace_block(text: str, name: str, content: str) -> str:
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    pattern = re.escape(start) + ".*?" + re.escape(end)
    updated, count = re.subn(pattern, lambda _: f"{start}\n{content}\n{end}", text, flags=re.S)
    if count != 1:
        raise SystemExit(f"README must have one {name} block")
    return updated


def refresh_commit_count(text: str) -> str:
    query = urlencode({"q": COMMIT_QUERY, "per_page": 1})
    try:
        result = get(f"/search/commits?{query}")
    except (URLError, TimeoutError) as error:
        print(f"Could not refresh the public commit count: {error}", file=sys.stderr)
        return text
    if result["incomplete_results"]:
        return text
    search = "https://github.com/search?" + urlencode({"q": COMMIT_QUERY, "type": "commits"})
    count = result["total_count"]
    label = "public commit" if count == 1 else "public commits"
    return replace_block(text, "commits", f"### [{count:,} {label}]({search})")


def main() -> None:
    repos = [
        r
        for r in get(f"/users/{USER}/repos?type=owner&sort=pushed&per_page=100")
        if not (r["fork"] or r["archived"] or r["private"]) and r["name"] != USER
    ]
    releases = []
    for repo in repos:
        for release in get(f"/repos/{USER}/{repo['name']}/releases?per_page=1"):
            if not release["draft"]:
                releases.append((release["published_at"], repo["name"], release))

    lines = ["### latest releases", ""]
    for published, name, release in sorted(releases, reverse=True)[:5]:
        tag = " (pre-release)" if release["prerelease"] else ""
        lines.append(
            f"- **{name}** [{release['name'] or release['tag_name']}]({release['html_url']})"
            f"{tag} · {published[:10]}"
        )
    lines += ["", "### recently worked on", ""]
    text = README.read_text(encoding="utf-8")
    # A repo with a project card is already introduced above the list.
    carded = {name.lower() for name in re.findall(rf'href="https://github.com/{USER}/([^"]+)"><img', text)}
    for repo in [r for r in repos if r["name"].lower() not in carded][:5]:
        description = f" · {repo['description']}" if repo["description"] else ""
        lines.append(f"- [{repo['name']}]({repo['html_url']}){description}")

    new = replace_block(text, "activity", "\n".join(lines))
    README.write_text(refresh_commit_count(new), encoding="utf-8")


if __name__ == "__main__":
    main()
