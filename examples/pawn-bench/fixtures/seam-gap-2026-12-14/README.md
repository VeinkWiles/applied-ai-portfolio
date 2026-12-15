# Seam gap fix, December 14, 2026: test output before and after

`kit_check.seam_share` counted only open-edge vertices within `SEAM_NEAR` (1 cm) of the neighboring region. A vertex moved further than that left the total, so a wider gap scored better than a narrow one: the same 4 of 20 cut vertices moved 5 mm scored 32 of 40 (80%, fail) and moved 20 mm scored 32 of 32 (100%, pass).

The fix, `kit_check.seam_check`, finds the cut from skin weights: an open-edge vertex with at least half its weight on another region's bones is on a cut, wherever it sits. The gate is the share of those cut vertices that coincide with another region ("accounted for"). The older within-1-cm match percentage is printed beside it and must also reach 85%.

| File | What it is |
|---|---|
| `before.txt` | The new tests run against the pre-fix checker. They stop at the 20 mm gap, which passes. |
| `before-sweep.txt` | The pre-fix score for gaps of 0 to 90 mm: 80% (fail) up to 9 mm, then 100% (pass) from 11 mm. |
| `after.txt` | The full fixture run against the fixed checker. Every gap from 1 to 90 mm fails at 32 of 40; all tests pass. |

The fixture meshes are invented (see `../README.md`). They are not Quaternius art and not a bench rerun.
