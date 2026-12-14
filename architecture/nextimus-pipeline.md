# Nextimus agent pipeline

This is described from the private repo's process docs and its pull-request history. The code isn't published.

The loop:

1. An issue is opened and labeled with a lane (mine or my collaborator's) and an area such as code or art.
2. An agent works on a branch named for the issue, never on `main`.
3. The agent opens a pull request. The title matches the issue, and the body starts with `Closes #<n>`.
4. Bishop, one of my agents, writes a structured review: Summary, Blockers, Should fix, Nits, Safety, Tests, and Done when.
5. A human merges. Agents aren't allowed to commit to `main` or merge themselves.

```mermaid
flowchart TD
  A[Issue opened and labeled] --> B[Agent works on a branch, not main]
  B --> C[Agent opens a PR<br/>title matches the issue; body starts with Closes #n]
  C --> D[Bishop writes a structured review]
  D --> E[Human merges]
```

I use Rook for gameplay, sim, networking, tests, and playtests; Knight, my Claude-based agent, for art and UI; Bishop for review; and GPT Codex on harder or alternate implementation work. Claude Code is the usual implementation tool on my lane, and SuperGrok helps with planning and review. My collaborator's agents stay unnamed here.

## Tests, in two layers

A headless rule suite is documented to print `ALL TESTS PASSED` or `FAIL:` lines. A bot-driven playtest suite is supposed to use real player input, meaning clicks and hotkeys instead of debug teleports.

The conventions I wrote into the project docs:

- Playtests exercise a feature the way a player would, without luck or skipped steps.
- Debug setup needs my OK and an open "redo" issue.
- A playtest that starts a server or bots should pass three consecutive runs at `--playtest-speed=4`.
- Known flakes are listed as flakes. We don't weaken an assertion to get a green run.
- Each agent gets its own ports so parallel Godot processes don't collide.

## Limits

Networking is ENet on a LAN and isn't encrypted yet. There's no public server. Some playtests are still flaky, including a `server_walk` case. The 10-part GameSim split (November 13 to 14, 2026) happened because a core file had grown too large to review. We extracted the parts, kept the playtests, and merged in pieces.

I merge the work. I didn't type every line.
