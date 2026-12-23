# Design

Keep the existing green terminal look, project cards, and native GitHub text. The hero uses `#050806` for its background, `#14321d` for its outline, `#dcfbe4` for the name, and `#39d353` for the cursor and grid accent.

The name uses system sans-serif. The prompt, subtitle, and achievements use monospace. Put the linked public commit count in native README text so it stays readable on phones.

On load, the name and achievements enter in sequence and a green pulse crosses the grid. The cursor blinks three times. The hero shows its static state with reduced motion.

Labels (card language line, prompt, grid legend) use `#6f9a7c`; the older `#3d6148` was too faint on the card background.

Phones get their own banner, `assets/hero-phone.svg`, through a `<picture>` source at 600 px and below: same content, stacked, so the text stays readable. Change both banners together. Cards are 400 px wide, two per row on desktop and full width on phones.

A card is for a project a visitor can open: the repo or its demo must be public. Smaller projects go in the "Smaller ones" line. Repos with a card are left out of "recently worked on".
