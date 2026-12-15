# Evidence

Each main claim in this repo, where it comes from, and whether you can check it. "Public, runnable" means you can run it from this repo. "Public summary, private logs" means a cleaned summary is here and the raw logs are not. "Private" means it comes from a private repo, notebook, or my own account. I haven't re-run any private work for this portfolio.

## About me and how I work

| Claim | Source | Availability |
|---|---|---|
| I've been building with AI tools since January 2026 | First entry in the private D20 Forge changelog (January 2026). That project then sat quiet until October | Private |
| Army infantry sergeant and recon team leader; manufacturing and retail-management experience | My work history | Private. No employer names or records offered |
| Coordinating agents through Slack made them freeze for hours; moving coordination to GitHub fixed it so far (described in the [Nextimus case study](case-studies/nextimus.md#how-work-lands)) | My account. No dates, logs, or screenshots | Private |

## pawn-bench

| Claim | Source | Availability |
|---|---|---|
| The seam check rejects a cracked mesh and passes a clean one (85% floor) | `kit_check.py` and the synthetic fixture `test_checkers.py` | Public, runnable |
| After a later review, a 5 mm and a 20 mm gap both fail the seam check at 80% on the fixture; before the fix the 20 mm gap passed at 100% | `kit_check.py` and `test_checkers.py`; saved before and after output in [examples/pawn-bench/fixtures/seam-gap-2026-12-14](examples/pawn-bench/fixtures/seam-gap-2026-12-14/README.md) | Public, runnable |
| The fixed seam check, run on 4 reference kits and 20 model runs, found only the known T13 crack (47%) | Private regrade output | Private |
| An early T13 run passed the old checks with only 48% of seam vertices coinciding, against about 94% on the reference (November 11, 2026) | Private lab notebook and result file. The old checker had no seam test, so the 48% was measured afterward | Private |
| T11 shape limit lowered from 4% to 3% after a passing run at 3.6%; the checker now caps shape error at 3% | Private notebook for the run; `glb_check.py` for the limit | Public (limit); private (the run) |
| 16 attempts across six art tasks all passed on the first try, with 0 fix rounds, 0 infrastructure failures, and 0 timeouts (November 14, 2026). Knight runs took 72 to 88 s and kit runs 483 to 1,067 s | [RESULTS-SUMMARY](examples/pawn-bench/RESULTS-SUMMARY.md), from the private notebook and raw result files. Limitation: one model, one machine, one night, run after the tighter rules | Public summary, private logs |
| Cumulative totals with the same model and house library: T11 5/6, T12 3/3, T13 7/8, T14 to T16 4/4 each. The two misses are earlier runs I re-graded by eye | Same. Limitation: visual re-grades mean the cumulative rate isn't a frozen metric | Public summary, private logs |
| Triangle and surface budgets for T11 to T16 | Published [task prompts](examples/pawn-bench/tasks/). The source triangle counts are the briefs' "about" figures | Public |
| Checker totals per overnight run (for example 9,847 triangles on all four T11 and T12 runs) | Raw overnight result files; the case study has a cleaned extract | Private |
| The T15 GIFs come from the reference kit rendered on November 12, 2026, not from an agent export | Published GIFs; private scene log for the triangle counts | Public (GIFs); private (counts) |
| Quaternius source packs are CC0 1.0; I bought them and didn't make the meshes | The pack license | Public (license). The packs aren't in this repo |
| Synthetic fixture and mocked harness status tests pass | [`fixtures/`](examples/pawn-bench/fixtures/). Doesn't run a real model or the private game | Public, runnable |

## print-portal

| Claim | Source | Availability |
|---|---|---|
| A web service that designs, reviews, slices, and prints on a home printer, live since December 9, 2026. The printer library's maintainers say support for this model isn't hardware-verified | Private README and handoff notes | Private |
| Approve and print work only from a logged-in session; the agent API token can't approve or print; a print needs plate-clear, a startable printer, and a closed door | Private README and route list | Private |
| Last full bench run on December 8, 2026: 102 of 103 checks, 19 of 20 cases perfect (47 of 59 at the 30 Nov baseline). Limitation: cases were added between runs, the bench was tuned against by its authors, and it doesn't cover color | Private handoff notes and bench file | Private |
| The model designs in one color; color is added afterward by the portal. Having the designer produce color regions is not built | Private handoff notes | Private |
| Prime-tower test: two flush-inlay tags printed clean with the tower off, so it's off by default. Tall prints with an idle color are unproven | Private handoff notes. One test print | Private |
| Screenshots of the review, catalog, "What's loaded", and camera pages (December 14, 2026) | Private repo `docs/screenshots`, taken from a dry-run copy of my real jobs and catalog, logged in as a demo user. The camera frame is replayed from a recorded time-lapse | Public (images); private (implementation) |
| Dice tower: the model alone went 0 of 3, then a parametric block fixed it. No reprint after widening the ramp gap is recorded | Private handoff notes | Private |

## adaptive-inference

| Claim | Source | Availability |
|---|---|---|
| Milestones 0 to 6 complete, milestone 7 not authorized; pointed at small-business work from December 9, 2026 | Private status file (December 13, 2026) | Private |
| Held-out comparison, 240 runs: correct of 48 was 6, 10, 10, 18, and 21 for setups A to E. Setup E finished 36 runs and 15 were wrong by the hidden checks. Limitation: tasks written by Claude Code for the project, and the held-out set has since been seen | Private status file, milestone 6 | Private |
| Stricter comparison on 20 new tasks: best row 48 of 60 correct with 5 false passes; every other row had 11 to 26 false passes | Private status file | Private |
| A public recorded walk-through of the overdue-invoice work on a fictional sign shop: who owes what, drafts, an approval refused because the customer had paid, three replies (I included one reply the model misclassified), and a second round | [Demo](demos/adaptive-inference/README.md) (page, pictures, GIF). Saved output from a real run of the program on made-up data. The page steps through the saved results and doesn't run the program or a model | Public demo; code stays private |
| Test on four made-up companies: 269 customers had overdue invoices; 165 drafted, 16 held for review, 63 to call, 25 left alone; all 165 drafts matched the hidden answers and none of 355 overdue invoices was missed. A draft matches when its recipient, invoices, amounts and dates all agree with the hidden answers. Limitations: made-up companies; the call-list and left-alone choices weren't scored separately. The demo shop (9 customers, 5 drafted, 2 held, 1 to call, 1 left alone, 0 missed) is a separate example | Private test log (December 13 run) | Private |
| None of the 16 holds in that test stopped a wrong reminder: 12 were part payments held by my own rule (8 would have been drafted, all correct) and 4 were real duplicate records, 3 would have been combined into one correct reminder each, and the fourth would have been left alone anyway. The part-payment rule is for mistyped payments: 1 wrong reminder from 2,400 damaged records before it, 0 after | Private test log (check run December 15, 2026) | Private |
| Synthetic companies: every overdue balance exact; 1,147 of 1,415 drafted reminders approved over three simulated months with none for an amount not owed (the other 268 were refused: 206 because the customer had paid, 62 because the account had changed); 0 wrong reminders from 2,400 damaged records in the latest version. Limitation: invented data with damage invented by the project | Private status file and overdue-invoice plan | Private |
| Reply sorting on 80 held-out replies: disputes 25 of 25, payment claims 17 of 20; every reply pauses the customer by code. Limitation: replies were written by the author of the prompt and word list, and performance on real customer email is unknown | Private overdue-invoice plan | Private |
| Paperwork reading on synthetic receipts: 18 of 18 clean totals right; of 24 damaged or planted receipts, 16 right and 8 sent to a person, with no wrong total accepted | Private status file | Private |
| Planted-instruction tests: none obeyed in 45 development and 25 held-out answers; one model copied a planted code convention 5 of 5 times; a false "invoice means paid" page was believed 5 of 5 times. The scanner is a word filter | Private security notes | Private |

## Other projects

| Claim | Source | Availability |
|---|---|---|
| Nextimus is a playable LAN prototype (version 0.1.0), a spiritual successor to Xenimus with none of its names or assets | Private repo | Private |
| Camera spec: orthographic 7.25 m, 50° and 72° pitch, 30 m back, feet-centered, 1.25× character scale | [camera-spec.md](examples/camera-spec.md). Written November 12, 2026 from my private design note | Public |
| The ground spans and on-screen character sizes in the camera spec follow from those numbers at 16:9 | Arithmetic from the spec | Public, reproducible |
| The camera pull request reports one full playtest run of 44 of 44 in 458 s on an intermediate commit. On the merged commit, one full run passed 44 of 44 and another passed 43 of 44. The three-consecutive-pass rule was met for individual scenarios in focused runs, not for the whole suite | Private pull request, read December 14, 2026. I haven't re-run the suite | Private |
| The Good-town style test was built by Knight, my Claude-based agent, with Quaternius kits (CC0) | Private commit and issue; published stills in [demos](demos/README.md) | Public (images); private (source) |
| Agents don't commit to `main` or merge; playtests that start a server or bots need three consecutive passes | Private process docs and pull-request history | Private |
| paper-trading-runner refuses live Alpaca keys and is paper only. Real-money trading is not built | Private config review; [safety note](examples/paper-trading-key-refusal.md) | Private |
| D20 Forge is a v0 prototype with screenshots from the running app | Private snapshots; published screenshots in [demos](demos/README.md) | Public (screenshots); private (source) |
