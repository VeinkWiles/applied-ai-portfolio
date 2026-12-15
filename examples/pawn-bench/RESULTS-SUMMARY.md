# pawn-bench results summary (cleaned)

Source: my private lab notebook and raw result files for the `night-1114.sh` set. Transcripts, raw `results/` files, preview paths, and handoff notes aren't included. Times are America/Chicago (CST). The model alias `q36` is Qwen3.6 35B A3B MLX, run through LM Studio and OpenClaw, with house library `tools/pare_lib.py`, on Blender 5.3.0.

## Overnight set, November 14, 2026, 12:13 AM to 2:54 AM

| | |
|---|---|
| Script | `night-1114.sh` |
| Result | 16 attempts across six art tasks (T11 to T16), all passed on the first try |
| Fix rounds | 0 |
| Infrastructure failures | 0 |
| Timeouts | 0 |
| Knight tasks T11–T12 | 4/4, 72–88 seconds per run |
| Kit tasks T13–T16 (three runs each) | 12/12, 483–1,067 seconds per run |

One model, one night, one machine, run after the seam and shape rules below were in place. It's not a leaderboard.

## Cumulative `q36` + house-library totals

These totals include earlier runs, not only the overnight set.

| Task | Passes | What the miss was |
|---|---|---|
| T11 (knight) | 5/6 | Earlier run regraded by eye: armor was visibly rougher than the reference at a 3.6% shape error, after the limit was tightened from 4% to 3%. |
| T12 (knight, helmet on) | 3/3 | None |
| T13 (male kit) | 7/8 | Earlier run was a harness PASS, then regraded: the body was split after decimation and seams cracked (48% coincident seam vertices vs. about 94% on the reference). A seams rule (≥85%) was added afterward. |
| T14 (female kit) | 4/4 | None |
| T15 (male hair kit) | 4/4 | None |
| T16 (female hair kit) | 4/4 | None |

As of that notebook entry, no kit run had yet needed a harness fix round. The model also had a habit of leaving eyebrows at source density, which I noted but didn't turn into an automatic failure.

The 16 runs are three passes of T13–T16 (12 kit runs) followed by T11, T12, T11, T12 (4 knight runs), matching `night-1114.sh`. This set doesn't include T1 to T7, and I only have the timing ranges above, not per-task timings.
