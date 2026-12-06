# News-image-05 v3 — build and verification notes

This is an independent PIL rebuild of **The World in One Day**, dated
**Saturday, 5 December 2026**, using the existing NEWS-v2.md selection.
No news was re-gathered. The other entries’ scripts were never read; only
the authorized source document and v2 reference image were used.

## What was rendered

- 3 lead scenes, 12 feature scenes in the specified order, and 20 briefs.
- 15 distinct layered editorial illustrations: aircraft and rescue boat;
  tunnel fire and truck; chip and falling-share graphic; courthouse/prison;
  military setting and clock; hearing room and transcript; mining camp;
  Hong Kong courthouse; Havana leaflets; UK/France denial; Machina Carta;
  South African ballot; Delhi family behind a window; Gambia marble drum;
  and a coalition-attributed Riyadh missile interception.
- Navy, red and cream hierarchy; 16px feature headlines; bold source/date
  chips and status badges; minimum 11px type throughout. Text inside the
  illustrations is drawn at final panel scale to preserve that minimum.
- A 106px map band with hand-traced coastlines, 15 numbered pins, precise
  source lat/lon anchors and leader lines. Pin type is 16px.
- All 18 DATE CHECK exclusions, with BepiColombo explicitly marked later;
  the illustration disclosure; no portraits or facial likenesses.
- 16 PNG panel files in panels/, plus full-size and 300px comparisons
  (v2 left, v3 right) and a standalone preview-300.png.

## Verification

1. PASS — python3 build_image.py completes; PNG is 1024 × 1024 RGB.
2. PASS — mkdir -p out and MAKEFUN_OUTPUT_DIR=out node main.ts complete;
   out/entry.png is byte-identical. PNG chunk CRCs and final IEND validated.
   The output directory contains entry.png only, with no dotfiles.
3. MIXED / STRICT 300px FAIL — final full-size image and final 300px image
   were viewed, with both v2/v3 comparisons. At full size all sections read
   and no visible overlap or cut-off words remain. V3 is clearly richer
   than v2 and improves hierarchy, source visibility and headline weight.
   At 300px the masthead, date, lead hierarchy, enlarged map numbers and
   section/brief structure survive; not every feature headline can be
   called reliably readable. This strict requirement is not claimed passed.
4. PASS — 3 + 12 + 20 = 35 unique, ordered items; exactly 16 panel PNGs.
   All 15 pin coordinates match NEWS-v2.md. Source rows have width asserts;
   pins have separation asserts. No text call uses a font below 11px, and
   every drawn text bounding box is checked against its canvas.
5. PASS against NEWS-v2.md — per-item fact/hedge assertions cover all 35
   entries, including 26 deaths (22 + 4), rescued pilot, Nvidia -7% and
   “material weaknesses”, Bolton 6 months, Hasan Sat 1pm CST, Huang 200+,
   Reko Diq five killed / several hostages / BLF claim, 3 Choi convictions,
   Cuba’s “violation”, UK/France’s “a new low”, Machina Carta, £800m,
   marble voting with no winner, Saudi-led coalition attribution, 6-4,
   £567,000 and 87 skulls. Item 34 is scheduled, with no match score.
6. PASS — DEVELOPING 1/7; REPORTED 3/9/10/11/12/13/15 and brief 29;
   all remaining lead/feature badges CONFIRMED.
7. PASS — abstract silhouettes only; disclosure present; MIT LICENSE present.

Two consecutive renders from the final script produced identical bytes.
The earlier audit warning during revision compared an old render to the
changed script; the audit now establishes a fresh baseline before checking
repeatability, and its final repeatability test passes.

## Remaining limits

The strict 300px feature-headline requirement remains unmet. Lead art is
120px high rather than the approximate 170px target; feature art is 60px.
These are recorded as layout compromises, not silently treated as passes.
Node 22 was unavailable: the copy gate ran on Node v24.22.1. main.ts uses
only fs/path/url, with no third-party dependencies or TypeScript-only syntax.
The renderer needs Pillow and DejaVu fonts to regenerate; the entry program
only copies the supplied PNG and does not need Python or fonts.

No files were pushed or submitted, and no competition submit, bundle or
check command was run. The v1/v2 references were not modified.

Final entry.png: **828,278 bytes**.

MD5: `f56e45c33e459ed32c6f6eb52687098b`

SHA-256: `233575553f16327da001eb14315e172a2b2e0ca76464c8f1eda984d1d0c732ef`

Source NEWS-v2.md SHA-256: `39a0aa451c194b1e9a6287dba99530789def1186dfcac8408eaa551769c6b5a4`
