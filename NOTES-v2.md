# Build notes — v2

`build_image.py` deterministically renders the Saturday 5 December 2026 page, 15 editorial scenes and a numbered world map with PIL. The final `entry.png` is PNG RGB, 1024 × 1024, 701,389 bytes (MD5 `d95d06ea7d8cc0c636ed5c9588064167`). The Node entrypoint validates PNG format and dimensions, copies it to the selected output directory, and checks the copied size; the tested output was byte-identical.

The visual and content checks passed: 3 leads, 12 features, 20 briefs, pins 1–15, and the requested badges and fact spot-checks. I viewed the updated page at full size and at 300 px. The Nvidia chip die now has circuit traces without the stray numeral. Brief text and source lines are compact at thumbnail size and easiest to read at full resolution.

Known limit: the map key and brief copy use small type to fit all 35 stories on one page. The eight named DATE CHECK exclusions are abbreviated for space.
