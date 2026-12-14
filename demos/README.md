# Demos

Screenshots and previews for the projects in this repo. Every image shows only my own work, or Quaternius and Kenney assets credited below. The adaptive-inference demo is real program output on made-up data: the shop, its customers and their messages are fictional. There are no paper-trading screenshots, and no image here is a mock-up of a result that didn't happen.

## Nextimus: Good town square

The first two are 1920×1080 captures from the real in-game camera, taken for the camera change described in the [case study](../case-studies/nextimus.md). Godot reported an orthographic size of 7.25 m with the player's feet at the center of the screen. The tall blue capsule is the player.

![Nextimus Good town square, 50° orthographic follow camera](nextimus-good-town-square-angled-50.png)

*50° angled follow camera.*

![Nextimus Good town square, 72° top-down follow camera](nextimus-good-town-square-top-72.png)

*The same position at 72° top-down.*

The next four are in-engine previews of a Good-town style test from October 23, 2026. Knight, my Claude-based art agent, built the scene. Buildings, nature, and props are [Quaternius](https://quaternius.com/) MegaKits (Medieval Village, Stylized Nature, Fantasy Props; CC0 1.0). Knight made the fountain, lamp posts, and ground textures. The original brief called for a 48 × 48 m square, and the playable square has since shrunk to 24 × 24 m.

![Good town square, angled: graybox vs style test](nextimus-good-town-angled-graybox-vs-style-test.png)

*Left: the graybox. Right: the style test, angled day view.*

![Good town square, top-down: graybox vs style test](nextimus-good-town-top-graybox-vs-style-test.png)

*The same pairing from the top-down view.*

![Good-town style test, angled day](nextimus-good-town-style-test-angled-day.png)

*Style test, angled day (1280×720).*

![Good-town style test, top-down day](nextimus-good-town-style-test-top-day.png)

*Style test, top-down day.*

## D20 Forge

Screenshots of the v0 app running on an iPhone, cropped and resized. Map tiles are [Kenney](https://kenney.nl/) Tiny Town and Tiny Dungeon (CC0). Character portraits are from a commercially licensed sprite pack I didn't author, and the raw sprite files aren't in this repo.

![D20 Forge party roster](d20-forge-party.jpg)

*Party tab: two test parties of up to four.*

![D20 Forge, Haven Village](d20-forge-haven-village.jpg)

*Adventure tab, Haven Village.*

![D20 Forge, Whispering Woods](d20-forge-woods.jpg)

*Adventure tab, Whispering Woods (danger 3).*

![D20 Forge party inventory](d20-forge-inventory.jpg)

*Party inventory with one character's gear expanded.*

![D20 Forge spells and recent events](d20-forge-spells-events.jpg)

*Adventure tab: travel choices, spell list, and recent events.*

## print-portal

Screenshots of the private print-portal, taken on December 14, 2026, from a demo copy of my real jobs and catalog. The designs in them were written by AI (the local model inside the portal, or Claude) at my direction, with my approval. Context is in the [case study](../case-studies/print-portal.md).

[![Time-lapse of the pen cup printing in four colors](print-portal-timelapse-pen-cup.gif)](print-portal-timelapse-pen-cup.mp4)

*A real print on the Flashforge Creator 5 Pro on December 14, 2026: a twisted hexagonal pen cup in four color bands. Claude designed the cup in OpenSCAD at my direction, with my approval, and I added it to the portal's catalog and printed it from there as-is. This is the portal's own time-lapse (a frame every 2 seconds), sped up 2.5 times here. I trimmed the first 17 seconds, when the print head was still moving into place before printing began. The [38-second MP4, 4.8 MB](print-portal-timelapse-pen-cup.mp4) plays at normal time-lapse speed.*

![The portal's camera page at the first band of a twisted hexagonal pen cup](print-portal-timelapse-first-band.png)

*The portal's camera page at the first band of the same pen cup. I replayed the frame from the print's time-lapse through the page, so this isn't a live view, even though the page says "Live".*

![The camera page mid-print, the lower bands done](print-portal-timelapse-mid-print.png)

*Mid-print, replayed the same way: the second band is done and the third is starting.*

![The camera page with the finished cup and the print head parked](print-portal-timelapse-finished.png)

*The finished cup, with the head parked.*

![The job page after the print, with its time-lapse video](print-portal-timelapse-job-page.png)

*The job page after the print. It reads "From the catalog" because I added the cup to the catalog first. The portal recorded its own time-lapse: 1,667 frames, one every 2 seconds, about 55 seconds of video before I trimmed it. The page's warning says the model's mesh isn't watertight; it printed fine as-is.*

![A design review page with 3D view, previews, and revision history](print-portal-design-review.png)

*The review page for a design the local model made, with its previews, a 3D view, and the revision history. The history shows my feedback sending it back for another try.*

![The Print it card, saying a person approves the preview and confirms the plate is clear before anything prints](print-portal-approval-note.png)

*The print card on a catalog item. It says I still check the preview and approve it, then confirm the plate is clear, before anything prints.*

![A design waiting for review, with the Approve this design button](print-portal-needs-review-approve.png)

*A design waiting for my review. I typed a one-line request for a keychain tag with my initials, and the local model wrote the OpenSCAD. The page shows its notes, a 3D view, and previews, with "Send back for revision", "Reject", and "Approve this design" below. Nothing is sliced until I approve, and nothing prints until I also confirm the plate is clear.*

![The What's loaded page listing the color in each of four material slots](print-portal-whats-loaded.png)

*The "What's loaded" page: the color in each of the printer's four material slots.*

![The portal's home page on a phone](print-portal-phone-home.png)

*The home page on a phone (390 px wide): printer status, the new-idea form, and the start of the job list. Sending an idea from my phone was the point of the project.*

## adaptive-inference

A recorded walk-through of the overdue-invoice work, on the books of a fictional sign shop. The saved results come from a real run of the program, and the page only steps through them. Context is in the [case study](../case-studies/adaptive-inference.md); the [demo page and its notes](adaptive-inference/README.md) are in this repo.

![Recorded walk-through of the overdue-invoice steps](adaptive-inference/overdue-invoices.gif)

*A recorded walk-through of the overdue-invoice steps on a made-up sign shop's books. It's saved output from a real run of the program, and nothing is sent.*

![An approval is refused because the customer has paid](adaptive-inference/overdue-invoices-4-approval-refused.png)

*A customer paid after its reminder was drafted. Approving makes the program read the books again, and it refuses. That's the check I wanted before anything goes out.*

The click-through version is [`overdue-invoices.html`](adaptive-inference/overdue-invoices.html). It's one file that loads nothing from the internet. Download it and open it in a browser.

## pawn-bench

Two stills are preview renders of passing exports from the November 14, 2026, overnight set. The three GIFs are Godot `Sword_Attack` loops of the T15 reference kit, rendered on November 12 with the harness `kit_scene` tool, so they show the reference kit and not agent output. All art is Quaternius (CC0 1.0); I didn't make the meshes or animations. The [case study](../case-studies/pawn-bench.md) has the full captions and numbers.

![T11 male Knight, helmet off, three-quarter preview](pawn-bench-t11-knight-threequarter.png)

*T11 male Knight, helmet off: 9,847 triangles and 4 surfaces.*

![T15 male hair kit, mixed loadout](pawn-bench-t15-male-kit-mix.png)

*T15 mixed loadout: 8,623 triangles and 9 surfaces.*

![T15 Sword_Attack, four loadouts, angled view](pawn-bench-t15-sword-attack-angled.gif)

*T15 reference kit, four loadouts, angled view.*

![T15 Sword_Attack, bare and Knight close view](pawn-bench-t15-sword-attack-close1.gif)

*Close view: bare and full Knight.*

![T15 Sword_Attack, Ranger and mix close view](pawn-bench-t15-sword-attack-close2.gif)

*Close view: full Ranger and mix.*
