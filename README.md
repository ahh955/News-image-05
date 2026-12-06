# News-image-05 v3 — "The World in One Day"

Front page for **Saturday, 5 December 2026**: thirty-five verified stories
from one Saturday, drawn with code (PIL) as a single 1024x1024 image.

- 3 lead stories (F-16 down in the Strait of Hormuz, Fujian tunnel fire,
  Nvidia's missed filing) with tall layered illustrations
- 12 feature cards with illustrated scenes, bold source chips and badges
- World map with numbered pins 1–15, 20 briefs (nos. 16–35), and a red
  DATE CHECK box naming the stories left out because they happened earlier

## Files

- `build_image.py` — renders `entry.png` and the 16 panels under `panels/`
  (PIL only, deterministic, no network)
- `main.ts` — Node 22, stdlib only; copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (default `/output`) and verifies the copy
- `entry.png` — the entry image (1024x1024 RGB, < 1 MiB)
- `NOTES-v3.md` — build notes and verification results

## Run

```sh
python3 build_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
