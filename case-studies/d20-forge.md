# D20 Forge

D20 Forge is an early mobile d20 game I built so I could play it, and one of my earliest AI-assisted projects. A note on names: D20 Forge is the project name, and the app itself is titled Realms of Valor. It's a v0 prototype, not a production app, built with agents in Vibecode on Expo and React Native.

A player builds a party of up to four, walks through a ten-step character creator, and opens a character sheet that supports level-up, including adding a class. The Adventure tab is the loop I cared about: travel between places, explore, fight, rest, shop, pick up quests, and cast a small set of spells. There's also a party inventory, a dice tab, and a recent-events log. The data comes from the d20 [SRD](https://en.wikipedia.org/wiki/System_Reference_Document) under the Open Game License 1.0a: seven races, eleven core classes, 35 skills, and a 272-spell SRD 3.5 list, with a subset wired to combat or location effects.

*Private source, so nothing here is runnable. These are screenshots of the app running on my iPhone, cropped and resized. The agents did the implementation. I owned the design, the prompts, and what belonged in v0.*

![D20 Forge party roster](../demos/d20-forge-party.jpg)

*Party tab, scrolled down: two test parties of up to four members each.*

![D20 Forge, Haven Village](../demos/d20-forge-haven-village.jpg)

*Adventure tab in Haven Village: the party bar, a village map, and actions to rest at the inn, shop, or open the quest board.*

![D20 Forge spells and recent events](../demos/d20-forge-spells-events.jpg)

*Adventure tab, scrolled down: travel choices, a Cast a Spell list, and the recent-events log.*

## Design decisions that were mine

- The in-app title is original. The rules are mechanics from the SRD with no Product Identity, and no Golarion or official unique names.
- v0 was meant to be playable, not complete. Battle maps, more town NPCs, day and night, and more of the bestiary were on the backlog, and some of it still is.
- Map tiles are [Kenney](https://kenney.nl/) Tiny Town and Tiny Dungeon (CC0). Character portraits come from a commercially licensed sprite pack I didn't author, and the raw sprite files aren't in this repo.
- A Hono, Prisma, and SQLite backend with better-auth is documented for future cloud sync and login, not as the center of the local game.

The application code is proprietary and the game content is under OGL 1.0a. There's no `test` script, so I have no passing count to quote. The in-app version is labeled v0. More screenshots are in [demos](../demos/README.md).
