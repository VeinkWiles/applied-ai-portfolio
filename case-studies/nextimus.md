# Nextimus

Nextimus is a playable LAN prototype of a persistent, online Good-versus-Evil game, built in [Godot](https://godotengine.org/) 4.7.2. It's a spiritual successor to Xenimus, not a clone, and it uses no Xenimus names, spells, towns, or assets. On a local network a player can move, fight, and play through quests. There's a command-driven game sim, data-driven items, opt-in PvP, towns and a side cave, pets, merchants, a bot-driven playtest suite, and a headless rule suite. The visuals are placeholders.

I work on it with a human collaborator, and I use several agents: Rook for gameplay and tests, Bishop for review, and Knight, my Claude-based agent, for art and UI. I make the design calls and merge the work. The agents write most of the implementation, tests, and review drafts.

*Private prototype (version 0.1.0). The source is in a private repository, and the numbers below come from its pull requests and issues. Networking is ENet on a LAN and isn't encrypted yet, some playtests are flaky, and there's no public server.*

## The camera spec I wrote myself

By mid-November the game could already do that loop, but the follow camera didn't feel like the game I had in my head. I wrote the numeric target myself instead of asking a model to "make it feel close." The full spec is in [examples/camera-spec.md](../examples/camera-spec.md):

- Orthographic projection, so ground scale is even on every side of the player.
- One size of 7.25 m for both views. Toggling views changes only the pitch, never the zoom or framing.
- The camera sits due south and 30 m back. In orthographic view that distance doesn't change scale. It just keeps the near plane from clipping.
- The screen center is the player's feet.
- The angled view is 50° down and the top-down view is 72° down.
- Characters stay authored at about 1.8 m, with 1.25× applied on the visual node. Walk speed and collision stayed put.

Claude Code implemented the spec in a pull request, and I reviewed and merged it on November 12.

**What the testing showed.** The pull request's description, which the agent wrote, reports one full playtest run of 44 of 44 scenarios in 458 seconds at `--playtest-speed=4`. That was a single full-suite pass on an intermediate commit. On the commit I merged, one full run passed 44 of 44 and a second passed 43 of 44. The one failure was `hidden_property`, which was already tracked as a known flake in issue #276: whether a weapon reaches exactly seven properties depends on random imbue rolls. I merged on that basis. PR #301 fixed the test the next day, and it then passed 10 runs in a row. A follow-up, #302, is still open to redo the test once the final item path is in. My rule for playtests that start a server or bots is three consecutive passes. The pull request shows that for individual scenarios in focused runs, but not for the whole suite. I didn't re-run the suite for this portfolio.

The close camera also exposed bugs the far camera had been hiding, including a yard path that ran through a training dummy and playtest clicks that landed off screen. Those fixes went in with the camera change. That's the outcome I want from a tight spec: the numbers stay mine, and the debugging is work I can review.

![Nextimus Good town square, 50° orthographic follow camera](../demos/nextimus-good-town-square-angled-50.png)

*The Good town square from the real in-game camera, 50° angled. The tall blue capsule is the player.*

![Nextimus Good town square, 72° top-down follow camera](../demos/nextimus-good-town-square-top-72.png)

*The same position at 72° top-down.*

## A style test for the town square

Knight built a Good-town style test in the engine, from a brief that called for a 48 × 48 m square. Buildings, nature, and props are [Quaternius](https://quaternius.com/) MegaKits (Medieval Village, Stylized Nature, Fantasy Props; CC0 1.0), and Knight made the fountain, lamp posts, and ground textures. The playable square has since shrunk to 24 × 24 m, with a further shrink still open as an issue.

![Good town square, angled: graybox vs style test](../demos/nextimus-good-town-angled-graybox-vs-style-test.png)

*Left: the graybox. Right: Knight's style test, same place and camera angle. More frames are in [demos](../demos/README.md).*

## How work lands

The pipeline is issue, branch, pull request, Bishop review, human merge. Agents don't commit to `main` or merge themselves. Playtests are supposed to play like a player, with clicks and hotkeys instead of debug teleports, unless I've approved a shortcut and opened a "redo" issue. Known flakes stay listed as flakes rather than being weakened until they pass.

Coordination used to go through a Slack channel. My agents froze for hours, because each one got buried in the whole chat history. I moved coordination to GitHub issues and pull requests, so each agent only sees its own task. That has fixed it so far. More on the pipeline in [architecture/nextimus-pipeline.md](../architecture/nextimus-pipeline.md).

Open work includes town dressing, spending attribute and skill points, loot-click rules, and encrypting the connection before any public server.
