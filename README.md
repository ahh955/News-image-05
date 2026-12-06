# The World in One Day

A code-rendered illustrated news front page for **Saturday 5 December 2026**:
3 leads, 12 features and 20 briefs, **35 stories** from NEWS-v2.md.

Render: `python3 build_image.py` (Pillow required).
Run: `MAKEFUN_OUTPUT_DIR=out node main.ts` (Node 22+, standard library only).
The program copies the supplied 1024 × 1024 RGB PNG without network access.

The 16 scenes and map are in `panels/`. Verification and thumbnail limits
are recorded in `NOTES-v3.md`; side-by-side comparisons are included.
