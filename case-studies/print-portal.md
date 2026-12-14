# print-portal

**Problem:** I wanted to send an idea, a photo, or an existing 3D file from my phone to a 3D printer at home, have a local model do the CAD work, and still be sure nothing prints until a person has looked at it and confirmed the build plate is clear.  
**Role:** I set the goal and the safety rules, and a person (me or the other account holder) approves designs and starts prints. Claude wrote the code in sessions I directed.  
**Tools:** Python (FastAPI, SQLite), a local Qwen3.6 35B A3B MLX vision model served by LM Studio, OpenSCAD, OrcaSlicer, a Flashforge Creator 5 Pro printer (four toolheads), Tailscale for remote access, and a Mac as the host.  
**Outcome:** The portal has been live on the real printer since 9 Dec 2026, in one colour and in up to four, per its README (13 Dec 2026). The first end-to-end print through the portal (a small pyramid, 9 Dec) went from submission to done, and the notes list further prints that came out as planned, including a two-colour print, a flush two-colour inlay with the prime tower off, and a three-colour 3MF model.  
**Evidence:** Private, described. Prototype. The code is in a private repository; I have not copied any of it, any config, or any photos into this portfolio. The numbers below are quoted from its README and handoff notes, and I did not re-run anything for this portfolio.  
**Limitations:** One printer, one machine, two user accounts. The bench was tuned against by the same people who wrote it, and it covers the designer, not the colour features. The AI designer still designs in one colour; colour is added afterwards. The printer library the portal uses says its support for this printer model has not been verified on hardware by its maintainers; the notes record that it works here, and I did not test it. I did not run the tests for this portfolio.

## What it is

print-portal is a small web service for turning a request into a print, with a human at every step that moves or heats the printer. You send it text, photos or sketches, or an existing STL, 3MF, OBJ, or STEP file, or you pick a ready-made item from its catalogue. A local vision model turns a request into a build spec, then writes OpenSCAD. The portal renders it, checks it, and shows previews and a 3D view. Someone reviews and approves it, the portal slices it with OrcaSlicer, and a person confirms the plate is clear before it goes to the printer.

Job states run designing, review (with feedback loops), slicing, ready to print, sending, printing, done or failed.

## The safety design

This is the part I care most about, and it lives in code rather than in a prompt.

- The model only writes CAD code. It has no access to the printer.
- Approve and print are possible only from a logged-in web session. The agent API token can submit ideas, send feedback, and read status, nothing else. There is no API route that approves or prints.
- Starting a print needs the plate-is-clear box ticked, the printer reporting a startable state, and the door closed. One print at a time. A queued job never starts itself after the previous one.
- The model's OpenSCAD cannot import arbitrary files, only the one reference file the portal gives it. Passwords are hashed and forms carry a CSRF token.
- The portal is designed to listen on the local machine only and be reached over a private Tailscale network. No ports are opened to the internet.

## How the designer is kept honest

I did not trust a good-looking preview, so the pipeline checks its own work. The spec step turns the request into millimetres, piece counts, and a "not included" list, and my own numbers always win over typical ones. After rendering, the portal checks size against the spec, piece count, and whether a requested through-hole is really enclosed. The model then looks at its own previews and may revise once or twice, but a revision that breaks a check the earlier version passed is rejected. Render errors are sent back to the model, with hints for the two OpenSCAD mistakes it repeats.

Two other pieces came from watching it fail:

- **A reference library** of 12 known-good designs, matched into the first prompt. `tests/test_library.py` renders each entry and checks it.
- **A bench** of 23 request cases in the repo (20 at the last full run), scored from geometry rather than by eye: does it render, sit on the bed, match the expected size, have the right piece count and holes. It has upload cases too. The library entry for a case's own answer is left out of the bench, so a score measures how the library helps on other items. The notes keep a run history: 47 of 59 checks at a baseline on 30 Nov, 58 of 59 after hook and clip blocks, 79 of 80 later that day, and 102 of 103 on 8 Dec (the last full run: 20 cases, 19 of 20 perfect) after upload cases and a hole check were added. Cases were added along the way, so that is not a like-for-like curve; the bench was tuned against by the people who wrote it, and it does not cover the colour features. The notes also name two weak spots: the spec step sees only an uploaded model's overall size, so "add holes in the other corners" is unreliable, and a keychain's engraved text is still missed now and then.

## Colour

Multi-colour printing is the largest part of the later work. The printer is a toolchanger: each of its four material slots feeds its own toolhead, so a colour change is a head swap, and a colour in the portal is a slot.

- Separate pieces can each pick a colour, and a plate with two or more colours becomes one multi-colour job.
- A colour 3MF keeps the colours its designer gave its parts: the portal reads them from the file and prints one object with a filament per part.
- "Add colours" on a catalogue item makes a colour version of it, either cut into bands by height or as an outside skin in one colour and the inside in another.
- Spools the printer cannot describe, such as a rainbow spool, can be noted in the portal, so the slot shows as that spool and is not chosen automatically.
- The approve form and the 3D view show the chosen colours before anything is sliced.

The prime tower was my call. I asked why a toolchanger needs one at all, so the portal first made the tower a per-job choice. On 11 Dec I compared a tag printed with the tower and one without and could barely tell them apart, so I then had a harder test run to settle it: two black tags with white letters inlaid flush, a colour swap on every layer, and the tower off. Both tags came out clean, with no cross-colour specks, so the tower is now off by default and "on" stays a choice. The same notes say that tall prints with an idle colour are still unproven, and they record that one slicer option ("tower only on layers with swaps") does not work on this printer. I watched the nozzle stay at print height after a tool change, so the whole tower was extruded in mid-air and left a tangle; the option was removed and only on and off remain. A related finding: purging into the part itself, which would save the tower's filament, is ignored by this slicer version on this toolchanger, and setting it globally collapsed a multi-colour model to a single filament. What does work, with the tower off, is that the slicer prints the same object first after each swap, so that object takes the ooze.

## What went wrong, and what I changed

- **The dice tower.** The notes say the model alone went 0 of 3: it hollowed the tower after adding ramps, or made ramps that blocked the chute. The fix was to stop asking it to draw that part and give it a parametric block that it calls. The first real print then showed the gap between ramps was too tight, because a tumbling cube is wider than its edge, so the block's default gap was widened. The notes do not record a reprint with the wider gap, and the d20 dice are untested.
- **A colour model came through as one colour.** A colour 3MF from Thingiverse became a one-colour job. It was sliced but never sent to the printer, and I had to approve it just to find out it had no colours. That led to reading the part colours out of such files and to showing the colours before approval. Colour that is painted onto triangles in the slicer, rather than assigned to parts, is still not read, and the code says so.
- **An outage and a frozen watcher.** On 10 to 11 Dec a restart while a camera stream was open left an orphaned old process, and the printer looked offline to the new one. The notes record the cause and the fix: a bounded shutdown and a wrapper that exits if its parent disappears. On 11 Dec a phone-notification send timed out and the printer watcher went silent, leaving a finished job stuck at "printing". The fix was time limits on printer status calls and polls, and closing a job whose finish the portal missed.
- **A print-in-place box.** A Thingiverse box with a closed lid printed with sagging bridges and stringing under the lid, because its supports were off. A third version with thin break-away supports was designed; the notes I read do not record how it came out.
- **Printer address.** The printer's static address was lost and the portal showed it as offline until the config was updated. The notes tell the next person how to check for this.
- **Brims, supports, and one slot.** The slicer's automatic brim welded a multi-part print into one sheet, so the portal now chooses a narrow brim unless a part is tall and thin, and supports are a per-job switch. One of the four material slots would not feed until 13 Dec; the notes say all four work now.

## What is built and what is not

Built: the pipeline above, a camera page relayed through the Mac, phone notifications for finished, failed, and paused prints, printer errors, and the first and last colour swap of a multi-colour print, a ready-to-print catalogue that packs multi-part kits across several plates, per-user batching, a can-sell filter for the licences of items taken from Thingiverse, jobs that can be cancelled after approval until printing starts, a time-lapse recorded on the Mac from the printer's camera, and import that turns an oversize part to fit the bed or caps its size slider. Thingiverse files are used as temporary copies under its API terms and are not stored in the repository.

Not built, per the project notes: the AI designer producing colour regions itself, and a phone notification when a design draft is ready for review.

## What an agent did and what I did

The project was started in a Claude chat and continued in Claude Code on the Mac, in sessions that start from a handoff file. Claude wrote the code. The working agreements in that file are mine: be direct, never guess a config key or a measurement, nothing destructive without asking, and never start a real print without a person confirming. The decision that approval stays in the web UI and never in the agent API is part of that design. The repo has about 5,000 lines of Python plus about 1,600 lines of tests, which I counted by reading the repo, not by running anything.

## Planned, not built

The two items above, which the repository's own "ideas, not built yet" list names. None of this is a claim about what it does today.
