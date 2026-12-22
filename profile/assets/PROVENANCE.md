# Where the profile's pictures came from

| File | What it is | Where it came from | When |
| --- | --- | --- | --- |
| `banner-dark.svg`, `banner-light.svg` | the profile's moving banner, for dark and light pages: Entheo Community's own mark comes together from thirteen puzzle pieces beside the name and the community's own first sentence, which show within the first second; then soft lights keep moving behind and around the whole mark | drawn by [`scripts/draw-puzzle-banner.py`](../../scripts/draw-puzzle-banner.py); the three-minute repeat added by `make-banner.py --again 180` from [drasticstatic/my-template](https://github.com/drasticstatic/my-template) | 2026-12-22 |
| `banner.svg` | the constellation: nine stars join into one, in the community's leaf green and wine; it now opens the members' part of the page | drawn by `make-banner.py`; its words changed on 2026-12-20 to "Entheo Community's corner of GitHub. Its own home is entheo.community." | 2026-12-15 |
| `icons/` | the icons on the profile | Lucide (ISC), recoloured | 2026-12-15 |

## What is inside the moving banner

- **The mark is the community's own and is not redrawn.** One copy of
  [`brand-assets/logo/entheo-community-mark-1671.png`](https://github.com/EntheoCommunity/brand-assets/blob/main/logo/entheo-community-mark-1671.png)
  (sha256 `9e6fed36…7a64`), scaled to 640 by 640 and stored as WebP inside each file, with its colours and shapes
  untouched. The puzzle pieces are windows cut onto that one picture. When they click together the whole picture
  takes their place, so the finished banner, and the banner a reader sees with reduced motion, shows the mark exactly
  as the community's own site serves it. All rights in the mark are Entheo Community's.
- **What keeps moving, and where.** Once the whole mark stands, two soft lights (leaf green and rose) go round behind it,
  a point of light travels a thin ring just outside it, twelve small lights beyond the petals' tips brighten in turn,
  the halo breathes and a few motes rise in the ground. All of it is drawn behind or outside the mark, never over it,
  so its shape and colours stay the community's own. Each loop ends exactly where it began. Every three minutes the
  lights go with the pieces and come back when the mark is whole again.
- **The words** are the community's name and its own first sentence, quoted exactly from
  [entheo.community](https://www.entheo.community/) (read 2026-12-15, and again on 2026-12-20), and "In its own words, from entheo.community".
- **The type** is the community's own site's: Cairo for the name and Nunito for the rest (both SIL Open Font License
  1.1), the latin files as the build of `entheocommunity.github.io` serves them, embedded so the banner asks no other
  server for anything.
- **Nothing reaches out:** no script, no link, no outside request. Motion runs only for readers who have not asked
  for less; with reduced motion the finished picture shows at once and nothing repeats.
