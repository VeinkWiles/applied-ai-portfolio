# pawn-bench

On November 11, 2026, I had a local AI model prepare a set of 3D character meshes for a game I'm building. The job is a squeeze: take source characters that run to tens of thousands of triangles and cut every outfit combination to 10,000 or fewer, without losing the skeleton, texture, or shape. One run came back as a pass from every automated check the harness had at that point. I inspected the export, with an agent helping me look, and the body had cracked apart along the cuts between its parts. Only 48% of the vertices along those seams still lined up, against about 94% on a reference build, with gaps up to about a centimeter.

The checks covered the size and shape of the model, not whether the pieces still lined up. I had my coding agent add a seam check with a minimum, and I counted that run as a miss.

![T11 male Knight, helmet off, three-quarter preview](../demos/pawn-bench-t11-knight-threequarter.png)

*A passing T11 knight export from the November 14 overnight set, as the harness previews it: 9,847 triangles and 4 surfaces. Not the cracked run. Art is Quaternius (CC0).*

pawn-bench is the harness around that kind of work. I decide the tasks, set the thresholds, stop bad runs, and decide when a checker is wrong. My coding agents wrote the harness and its checkers, and other agents produce the exports it grades.

**Run the public fixture** (standard-library Python, no Blender or model needed):

```bash
python3 examples/pawn-bench/fixtures/test_checkers.py
```

The last line should read `ALL FIXTURE TESTS PASS`. Along the way the fixture prints some failure messages on purpose, because it checks that bad meshes fail. It builds small invented meshes and runs the published checkers on them, including a cracked seam and gaps of 5 mm and 20 mm that must fail, and a clean seam that must pass.

*Public here: the harness, the T1 to T16 task prompts, the checkers, the fixture, a cleaned [results summary](../examples/pawn-bench/RESULTS-SUMMARY.md), and selected preview renders. Reported from private logs: the overnight totals below.*

## The seam check

The old checkers scored triangle budget, surfaces, look, and shape. None of them measured whether neighboring body regions still met edge to edge. The art skill file already told the agent not to cut a region down after splitting the body. The model did it anyway, and the harness printed PASS.

The rule I chose: among the open-edge vertices of one body region that sit within 1 cm of another region's open edge, at least 85% must coincide exactly (`SEAM_MIN = 0.85`, `SEAM_NEAR = 0.01` m). I set the floor under the 94% reference so a clean split has some room. Later passing runs landed between 87% and 93%.

I considered leaving it as a written rule in the skill file. That was the thing that had just failed, so I wanted a number a script could check.

The next run under the new rule passed at 93% in 477 seconds. The public fixture covers the rule: coincident seams (8 of 8), a cracked seam (0 of 8), and a pair at the boundary (85% passes, 80% fails).

### A flaw in the seam check itself

A later review found a flaw in the seam check itself. It only counted seam vertices within 1 cm of the neighboring part, so a vertex that moved farther dropped out of the total, and a wider gap could score better than a small one. On the test fixture, a 5 mm gap failed at 80% while a 20 mm gap passed at 100%. My coding agent changed the check to find the cut vertices from skin weights, so a moved vertex still counts. Now the 20 mm gap fails at 80%, the same as 5 mm, and the check is stricter than before. A regrade of 4 reference kits and 20 model runs turned up only the crack I already knew about, T13-q36 at 47%. Runs outside those 24 weren't regraded.

The same fixture, with the same 4 of 20 cut vertices moved, before and after the change:

| Gap | Before: share still meeting | After: cut vertices accounted for |
|---|---|---|
| 5 mm | 32 of 40 (80%), fail | 32 of 40 (80%), fail |
| 20 mm | 32 of 32 (100%), pass | 32 of 40 (80%), fail |
| 11 to 90 mm | 32 of 32 (100%), pass | 32 of 40 (80%), fail |

The saved before and after test output is in [examples/pawn-bench/fixtures/seam-gap-2026-12-14](../examples/pawn-bench/fixtures/seam-gap-2026-12-14/README.md).

### The shape limit

The same week I compared a T11 knight export to its reference in Quick Look and saw rougher armor than a 4% shape limit was supposed to allow. One passing run sat at 3.6%. I lowered the limit to 3% and counted that run as a miss.

## What the overnight run showed

On November 14 a local model ran 16 attempts across six art tasks (three passes of T13 to T16, then four knight runs of T11 and T12). All 16 passed on the first try, with no fix rounds, infrastructure failures, or timeouts. Knight runs took 72 to 88 seconds and kit runs 483 to 1,067 seconds. These figures come from my private lab notebook and raw result files, which are not published.

That night ran after the seam and shape rules existed, so it measures the model against the tighter checks. Across all recorded runs through November 14, including the two earlier misses, the totals are T11 5/6, T12 3/3, T13 7/8, and T14 to T16 4/4 each. The misses are the seam run and the 3.6% run above. I kept them in.

I ran six tasks on one machine with one model that night. A full rerun needs a private frozen copy of the game, the Quaternius source packs, Blender, and a local model host (see [REPRODUCING.md](../examples/pawn-bench/REPRODUCING.md)).

## How a run works

The harness sits on a frozen checkout of the game with no remotes, so a run can't wander into later work. `run.sh` starts an agent on a clean branch and grades the result with checkers.

T1 to T7 are Godot and [GDScript](https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/index.html) tasks: questions, tests, a small feature, a log summarizer, a data-and-code change, a save-compatibility bugfix, and a multi-turn requirement change. T6 starts from an older snapshot so the model has to fix a bug that is already fixed on `main`, with a hidden test file beside the prompt.

T8 to T16 are art tasks. The model pares [Quaternius](https://quaternius.com/) source characters to a triangle, material, seam, and shape budget while keeping the original skeleton, UVs, vertex colors, and skin weights. A *surface* is one mesh primitive, and a *loadout* is a combination of equipped pieces. I bought the source packs (CC0 1.0); I didn't make the meshes or animations, and the harness grades the paring and loadout work, not authorship. Misses from infrastructure or provider errors aren't counted against the model.

I use it to compare models and harnesses (OpenClaw against a direct LM Studio path) and to decide when a rule is strict enough. Architecture: [pawn-bench-harness.md](../architecture/pawn-bench-harness.md).

## The budget, in numbers

For T11 and T12 the export must stay at 10,000 triangles or fewer and 6 surfaces. The source figures are in the [results notes](#results-notes) below.

For T13 to T16 every loadout must stay at 10,000 triangles or fewer and 12 surfaces, including the bare body, the full Ranger, the full Knight, and the heaviest mix.

Checker totals for the heaviest loadout on the 16 overnight runs (reported from the raw result files):

| Task | Runs | Heaviest loadout, triangles | Surfaces (limit) |
|---|---|---|---|
| T11 (helmet off) | 2 | 9,847 | 4 (6) |
| T12 (helmet on) | 2 | 9,847 | 4 (6) |
| T13 (male kit) | 3 | 9,598; 9,660; 9,937 | most 10 (12) |
| T14 (female kit) | 3 | 9,992; 9,990; 9,821 | most 10 (12) |
| T15 (male hair kit) | 3 | 9,977; 9,955; 9,995 | most 10 (12) |
| T16 (female hair kit) | 3 | 9,947; 9,853; 9,908 | most 10 (12) |

## Previews

The T15 still is a harness preview render of a passing export from the November 14 set (the T11 still is at the top). The GIFs are Godot `Sword_Attack` loops of the T15 reference kit, rendered on November 12 with the harness `kit_scene` tool, so they show the reference kit rather than agent output. Art is Quaternius (CC0).

![T15 male hair kit, mixed loadout](../demos/pawn-bench-t15-male-kit-mix.png)

*T15, mixed loadout (ponytail, Knight torso, Ranger arms, legs, and boots): 8,623 triangles and 9 surfaces. The heaviest loadout in that run was 9,995.*

![T15 Sword_Attack, four loadouts, angled view](../demos/pawn-bench-t15-sword-attack-angled.gif)

*T15 reference kit, four loadouts (bare, full Knight, full Ranger, a mix) at 6,759, 9,460, 9,552, and 8,862 triangles. The source rig and skin weights are kept, so the clips still play.*

Two close-up GIFs from the same scene: [bare and Knight](../demos/pawn-bench-t15-sword-attack-close1.gif), [Ranger and mix](../demos/pawn-bench-t15-sword-attack-close2.gif).

## Results notes

- Source triangles for T11 and T12: the four source figures in those briefs are about 25,200, 4,800, 1,700, and 1,000 triangles, 32,700 in total with the helmet on. The T11 brief (helmet off) puts the starting total at about 31,000, so roughly one triangle in three is kept. The knight arms alone are about 9,100 triangles in the source.
- Source triangles for T15: the brief notes that the Knight arms alone are 9,144 triangles in the source and the Ranger boots 9,172.
- All four T11 and T12 runs recorded 9,847 triangles, which is why the same figure appears for both tasks in the table.
