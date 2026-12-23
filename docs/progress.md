# Progress

## 2026-12-01

Added a linked public commit count below the profile banner. GitHub Search returned 700 public commits at the time of the change, and the activity workflow refreshes the count alongside the existing release list. Added a staggered hero entrance and a sweep over the existing grid.

## 2026-12-23

Refreshed the profile to match the current projects. Second Look (CASSINI Hackathon) and Siren got cards; iron-dust and opsys moved to the "Smaller ones" line. The gymzapisnik card linked to a private repo (404 for visitors) and now goes to the public `gymzapisnik-beta`. Added the merged zizmor contribution.

On phones the banner text was too small, the "what I use" block was cut off and the card labels were faint. The banner now has a phone version, the block is a list, and the labels are lighter. "Recently worked on" no longer repeats projects that have a card.

All 26 README links returned 200 without a login. Lesson: GitHub's standalone markdown API wraps images inside `<picture>` in a link, which stops the phone version from loading in a local preview. Repo pages do not do this, so check the pushed branch.
