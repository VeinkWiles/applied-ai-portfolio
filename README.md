# Kevin Lewis

**Applied AI | Workflow Automation | AI Evaluation**

Green Bay, WI · [GitHub](https://github.com/VeinkWiles) · [Email](mailto:kevinlewis.dev@outlook.com) · [LinkedIn](https://www.linkedin.com/in/kevin-lewis-31287865)

I'm building a game, and I wanted to see how much detail a local AI model could strip out of a 3D character without ruining it. One version passed every automated check I had. When I looked at it, I could see gaps where the body parts were supposed to meet.

The checks covered the size and shape of the model, not whether the pieces still lined up. I had my coding agent add a seam check with a minimum, and I counted the original run as a miss.

I'm a former Army infantry sergeant and recon team leader, a former retail store manager, and I now work in manufacturing in Green Bay. Most of my working life has been about figuring out how to get a job done, what can go wrong, and how to catch mistakes before they get expensive. That carries over into how I work with AI, which I've been doing since January 2026.

I'm looking for work in AI evaluation and QA, AI workflow automation and agent operations, and technical product or prototyping. For small-business help, see [SMALL-BUSINESS.md](SMALL-BUSINESS.md).

## Featured projects

1. **[pawn-bench](case-studies/pawn-bench.md)**: I use pawn-bench to test coding and 3D art agents on repeatable tasks. You can run the mesh checks locally with Python.
2. **[print-portal](case-studies/print-portal.md)**: a web service that turns an idea, photo, or 3D file into a print on my home 3D printer. I review the design and confirm the build plate is clear before starting a print. Private; described without code.
3. **[adaptive-inference](case-studies/adaptive-inference.md)**: a local-model system for small-business paperwork. Plain code computes overdue balances, templates draft the reminders, and a person approves. Tested on synthetic companies only; private. [Recorded walkthrough of the demo](https://github.com/VeinkWiles/applied-ai-portfolio/tree/main/demos/adaptive-inference).

## How I work with AI

I use AI agents throughout development. They write much of the code and help with debugging, testing, and reviews. I decide what we're building, define what counts as a successful result, review the output, and make the final call on what gets merged or deployed. The case studies say which parts the agents did and which parts I did.

## Other projects

- **[Nextimus](case-studies/nextimus.md)**: a playable LAN prototype of an online Good-versus-Evil game, and a spiritual successor to Xenimus. I specified how much ground a player should see from each [camera angle](examples/camera-spec.md).
- **[D20 Forge](case-studies/d20-forge.md)**: an early mobile d20 game prototype, with a few screenshots.
- **[paper-trading-runner](case-studies/paper-trading-runner.md)**: a paper-only trading runner that refuses live keys.

## Public demos and reproducibility

Public here: the pawn-bench harness, task prompts, and checkers, a synthetic checker fixture, the Nextimus camera spec, and selected previews. Also a recorded adaptive-inference walk-through: real program output on a fictional shop's data, labeled as such. No mocked-up screenshots. Reported from private logs and repos: the overnight pawn-bench totals and every number for print-portal and adaptive-inference. To run the fixture:

```bash
python3 examples/pawn-bench/fixtures/test_checkers.py
```

More: [pawn-bench results](examples/pawn-bench/RESULTS-SUMMARY.md), [what a rerun needs](examples/pawn-bench/REPRODUCING.md), [architecture notes](architecture/), [demos](demos/README.md), including the [adaptive-inference walk-through](demos/adaptive-inference/README.md).

## Evidence and license

[EVIDENCE.md](EVIDENCE.md) lists each main claim with its source and whether you can check it. [SECURITY.md](SECURITY.md) says what this repo leaves out. My writing and harness files are [MIT](LICENSE). Third-party art, including Quaternius and Kenney assets, is credited where it appears and keeps its own license.
