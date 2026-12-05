# NOTES — make.fun news-image-20261205, "MERIDIAN LEDGER"

Day: **Saturday 5 December 2026**. Competition: news-image-20261205 ($100, 50 places, free).
Source of truth: NEWS.md (35 items, 0 fake). Layout model: news-21 v2 newspaper
(masthead + stat strip + 3 leads + 12-card feature grid + world map + briefs
16–35 + DATE CHECK box), following the one reference image viewed
(~/workspace/makefun-news04-v4/entry.png, image only — no code read from any
other entry; build_image.py and main.ts written from scratch in this session).

## Files
- `build_image.py` — renders entry.png + 16 panels in `panels/`. PIL only,
  deterministic (fixed seed, no timestamps, no network).
- `main.ts` — Node 22, stdlib only (fs/path/url); copies entry.png to
  `$MAKEFUN_OUTPUT_DIR` (default `/output`) and verifies the copy size.
- `entry.png` — the entry image.
- `panels/` — 16 illustrated panels: 3 leads + 12 features + 1 world map.
- `NEWS.md` — the verified item list.

## entry.png
- Size: 1024 x 1024, RGB, **173,600 bytes** (limit 1,048,576)
- MD5: `8673e3b4aecb3356e454bc34044707b3`
- Panels: 16 (lead1_f16, lead2_tunnel, lead3_nvidia, feat4–feat15, map_world)

## Verification (all done 5 Dec 2026)
- `python3 build_image.py` — renders clean; final layout y = 1009 of 1024.
- Local gate: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts` —
  `out/entry.png` byte-identical to `entry.png` (same MD5), 1024x1024, < 1 MiB.
- Viewed entry.png at full size and as a 300px downscale: masthead, date,
  stat strip, leads, feature grid, map, briefs and DATE CHECK box all legible;
  no overlaps or cut-off words after fixes (see below).
- Story count audited against NEWS.md: 3 leads (1–3) + 12 features (4–15) +
  20 briefs (16–35) = **35, none missing/duplicated/swapped**.
- Fact spot-checks: 26 dead (22 at scene + 4 in hospital), F-16 pilot
  rescued, Nvidia −7% / "material weaknesses", Bolton 6 months, Hasan
  execution Sat 1pm CST, Huang 200+ "don't recall", Reko Diq "several
  hostages" with BLF claim + military official 3–4 (no firm count), 3
  convicted in Choi murder, Cuba "violation" as Cuba's word, UK/France
  "a new low", "Machina Carta", £800m backlog, 87 fossil skulls, US$50m
  Woodside savings. Item 33 printed as a scheduled fixture with no score.
- DATE CHECK box names only the 8 excluded items from the task spec
  (Papua toll, RBI rate rise, Sarov blast, Tesla FSD China, TSMC $100bn,
  Fiji quake, Ladakh turnout — all 4 Dec; CAT answer key 3 Dec).
- Badges match NEWS.md: DEVELOPING on 1 and 7; REPORTED on 3, 11, 12, 13,
  14, 15; CONFIRMED on the rest of leads/features.
- No likenesses of real people anywhere; all scenes are programmatic
  illustrations (disclosure line printed on the page).

## Fixes made after first render
1. Stat strip text overflowed both edges — shortened font to 11px bold
   (measured 952px wide, fits the 1000px band).
2. Lead-1 jet looked like a whale — redrawn with fuselage, swept main wing,
   tail fin, tail wing and cockpit window; now reads as a jet.
3. Feature 5 and 7 summaries were truncated by the 2-line cap — shortened
   (measured to wrap to exactly 2 lines) so "years." and "ongoing." survive.
4. Map pins 2/10 (Fujian/Hong Kong) and 11 (Cuba) overlapped neighbours —
   added pixel offsets; latitude range widened (75 to −60) so continents
   read better in the short map band.

## Honest limits
- The world map is schematic (simplified continent polygons, equirectangular);
  pin positions follow NEWS.md lat/lon but are approximate at this scale.
- Illustrations are simple flat PIL drawings, not detailed artwork; the
  tunnel truck and some feature icons (scales of justice, ballot box) are
  small and stylised.
- Briefs at 9px are small but legible at full size; at 300px wide the body
  text is only a texture — headlines, numbers and structure still read.
- No human played or judged this image; verification is the checks above only.

## Not done (per task)
- Nothing submitted, nothing pushed to GitHub, no repo created.
