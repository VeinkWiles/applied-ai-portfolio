# pawn-bench harness

The sanitized scripts are in [examples/pawn-bench/](../examples/pawn-bench/). `run.sh` is the entry point: `run.sh <T1..T16> <model alias>`. Optional environment variables cover thinking level, timeouts, whether a failed check may be retried (`FIX`), and whether the agent runs through OpenClaw (the default) or a direct [LM Studio](https://lmstudio.ai/) path.

A typical run:

1. The harness uses a frozen Nextimus checkout. In this published copy the path comes from `NEXTIMUS_PAWN`, not from a hard-coded home directory.
2. It checks out a known base (`main`, or `tasks/T6.base` for the save-compatibility task).
3. It creates a dated work branch and starts an OpenClaw agent named `pawn`, configured outside this repo. The published `agent/SYSTEM.md` is the prompt that belongs in that config. `run.sh` doesn't pass the file in, but the optional `AGENT=direct` path loads it by default.
4. Checkers grade the result. For Blender tasks they are `glb_check.py`, `kit_check.py`, `kit_loadout.py`, and the house library `pare_lib.py`.
5. Infrastructure and provider errors aren't scored as model failures. Interrupting a run is supposed to clean up and return the checkout to `main`.

```mermaid
flowchart TD
  A[Frozen Nextimus checkout] --> B[Checkout known base: main, or T6.base]
  B --> C[Dated work branch]
  C --> D[Agent starts with agent/SYSTEM.md]
  D --> E[Checkers grade the result]
  E --> F[Report: pass, fail, or infrastructure error]
```

You can run the [synthetic checker fixture](../examples/pawn-bench/fixtures/) without the private checkout. A full task rerun needs more; see [REPRODUCING.md](../examples/pawn-bench/REPRODUCING.md).

`night-1114.sh` is a thin wrapper that runs the November 14, 2026, overnight set from the script directory. Model alias `q36` is Qwen3.6 35B A3B MLX in LM Studio, and other aliases in `run.sh` cover local and API models. The skill file `skills/blender-rigged-pare/SKILL.md` is what the art tasks are supposed to follow.

The Quaternius source packs used by T8 to T16 are CC0 1.0 and aren't in this repo. Point `QUATERNIUS_SOURCE` at a local copy to rerun those tasks (`KIT_SOURCES` is a fallback alias). The scripts don't auto-load `.env`. Raw transcripts, `pawn-logs/`, and handoff notes stay private. The cleaned summary is [RESULTS-SUMMARY.md](../examples/pawn-bench/RESULTS-SUMMARY.md).
