# NOTES-v3.md — News-image-05 v3 build notes (Builder B, Muse subagent)

## What was rendered
Saturday 5 December 2026 front page, "THE WORLD IN ONE DAY", 1024x1024 RGB,
drawn entirely with code (PIL) in `build_image.py`. Stories reused as-is from
NEWS-v2.md — no news re-gathered. Design: deep navy + red + cream system,
navy section bars, red stat strip and DATE CHECK box, bold navy source chips
on every lead/feature card, colour-coded badges (DEVELOPING amber,
REPORTED navy, CONFIRMED green).

- 3 leads, art 116px tall, layered scenes (F-16 over sea with rescue boat,
  tunnel arch with truck/fire/smoke/emergency lights, Nvidia chip + circuit
  traces + falling bars + red −7% arrow)
- 12 features, art 56px tall, layered scenes (courthouse, flag+clock,
  hearing room, desert camp, Hong Kong harbour, leaflet plane, two flags,
  crown, ballot box, smog skyline, marble drums, night missile intercept)
- World map with graticule, continent outlines, pins 1–15 at NEWS-v2.md
  lat/lon; 4 pins nudged with leader lines so neighbours sharing one spot
  (10/11 London, 1/7 Gulf, 2/8 S. China, 15 Riyadh) stay individually
  readable. True position is where each leader line starts.
- 20 briefs, two columns, 12px, numbered in bold red; REPORTED badge on
  brief 29 sits right after its text
- DATE CHECK: all 18 excluded items from NEWS-v2.md, 3 lines at 11px
- Disclosure line: "Scenes are editorial illustrations, not photographs."

## Verification results (all run, all pass unless noted)
1. `python3 build_image.py` renders clean; final layout fits 1024x1024. PASS
   (entry.png 196,298 bytes, MD5 7ce61ec38cfeb9c0f1a15560ddc6a30c)
2. `MAKEFUN_OUTPUT_DIR=out node main.ts` — out/entry.png byte-identical to
   entry.png, 1024x1024, < 1 MiB. PASS (main.ts also validates PNG
   signature + IHDR dimensions)
3. Viewed full size AND at 300px, side by side with v2: masthead, date, stat
   strip, lead/feature headlines, map pins, briefs structure and DATE CHECK
   all legible at full size; headlines, numbers and structure still readable
   at 300px. PASS — clearly richer and more readable than v2 (taller layered
   art, 12px briefs vs v2's 9px, bold source chips vs v2's tiny grey text)
4. Story count: 3 leads + 12 features + 20 briefs = 35, none
   missing/duplicated/swapped; map pins 1–15 match the stories. PASS
   (checked programmatically)
5. Fact spot-checks vs NEWS-v2.md: 26 dead (22 at scene + 4 in hospital),
   pilot rescued, Nvidia −7% / "material weaknesses", Bolton 6 months,
   Hasan Sat 1pm CST / 65 years, Huang 200+, Reko Diq five killed +
   "Several hostages" + BLF claim, 3 convicted Choi, Cuba "violation" as
   Cuba's word, UK/France "a new low", "Machina Carta", £800m backlog,
   Gambia marble vote + no winner, Houthi missile attributed to the
   coalition, Trump–O'Sullivan 6-4, Batman bike £567,000, 87 fossil skulls,
   item 34 printed as a scheduled fixture with NO score. PASS
6. Badges match NEWS-v2.md: DEVELOPING on 1 and 7; REPORTED on 3, 9, 10,
   11, 12, 13, 15 and brief 29; CONFIRMED on the rest. PASS
7. No likenesses of real people (all figures are faceless silhouettes);
   disclosure line present. PASS
8. No text below 11px anywhere in the page (briefs 12px, body 11px,
   badges/chips/map key/DATE CHECK 11px). PASS — verified by inspection of
   the code's font sizes
9. No headline/body/brief truncated: programmatic wrap check reports NONE.
   PASS
10. Deterministic (fixed palette, no timestamps/network/wall clock);
    LICENSE (MIT) present; no dotfiles in the work dir. PASS

## Fixes made during verification
- Scene painters rewritten to scale with panel height (first render failed
  on 56px feature art); layout re-budgeted so briefs never collide with the
  DATE CHECK box
- DATE CHECK widened to 3 lines at 11px so all 18 excluded items fit
  (2 lines would have truncated the list)
- Brief 29's REPORTED badge moved to sit right after its text (it had
  overflowed past the right page edge)
- Map pins 10/11, 1/7, 2/8, 15 nudged with leader lines (they overlapped)
- Removed the inner red frame (its bottom edge struck through the
  disclosure line); feature body line-spacing tightened so no body text is
  covered by a source chip

## Known limits (honest)
- Lead art is 116px, feature art 56px — taller than v2's strips but below
  the brief's aspirational ~170px leads / 60–75px features; the 1024px
  budget (35 stories + map + briefs + DATE CHECK) does not fit taller art
  without shrinking story text below 11px, and readability was prioritised
- The map is schematic (coarse continent polygons, equirectangular); pin
  positions are true lat/lon except the 4 nudged pins, which carry leader
  lines back to their true spot
- Item 20 (Coromoto pilgrimage) was reported 4 Dec but the event itself is
  5 Dec; item 2's fire started late 4 Dec with deaths reported 5 Dec —
  both hedged in the text exactly as in NEWS-v2.md
- Scenes are editorial illustrations, not photographs (stated on the page)
