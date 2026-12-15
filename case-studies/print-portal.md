# print-portal

I wanted to send an idea, a photo, or an existing 3D file from my phone to the 3D printer at home, have a local model do the CAD work, and still be sure nothing prints until a person has looked at it and confirmed the build plate is clear. print-portal is the web service I had Claude build for that. It's been live on the real printer since December 9, 2026.

*Private prototype. The code is in a private repository, and none of it, or its configuration, is in this repo. The screenshots below are from a demo copy of my real jobs and catalog. Numbers come from the project's README and handoff notes and were not re-run for this portfolio.*

<table>
<tr>
<td width="50%" valign="top"><a href="../demos/print-portal-timelapse-pen-cup.mp4"><img src="../demos/print-portal-timelapse-pen-cup.gif" alt="Time-lapse of the pen cup printing in four colors"></a><br><em>Time-lapse of the four-color pen cup, recorded by the portal's helper script after the built-in recorder failed at the start of the print. A real print on the Flashforge Creator 5 Pro on December 14, 2026. The cup is a Claude design (written in OpenSCAD at my direction, with my approval), printed from the portal's catalog. The <a href="../demos/print-portal-timelapse-pen-cup.mp4">38-second MP4 (4.8 MB)</a> plays at normal speed.</em></td>
<td width="50%" valign="top"><img src="../demos/print-portal-needs-review-approve.png" alt="A design waiting for review, with the Approve this design button"><br><em>The KL keychain is the local model turning a one-line request into CAD. It's waiting for my review, with a button to send it back, reject it, or approve it, and nothing is sliced until I approve.</em></td>
</tr>
</table>

## How a request becomes a print

You send text, photos or sketches, or an STL, 3MF, OBJ, or STEP file, or pick a ready-made item from the catalog. A local vision model (Qwen3.6 35B A3B, served by LM Studio) turns the request into a build spec, then writes OpenSCAD. The portal renders the result, checks it, and shows previews and a 3D view. A person reviews and approves it, the portal slices it with OrcaSlicer, and a person confirms the plate is clear before it goes to a Flashforge Creator 5 Pro. Jobs move through designing, review (with feedback loops), slicing, ready to print, sending, printing, and done or failed.

Under the hood it's Python (FastAPI, SQLite) on a Mac, reached over Tailscale.

![The portal's home page on a phone](../demos/print-portal-phone-home.png)

*The home page on a phone: printer status, the new-idea form, and the start of the job list.*

![A design review page with 3D view, previews, and revision history](../demos/print-portal-design-review.png)

*The review page for a design the local model made, with its previews, a 3D view, and the revision history. The history shows my feedback sending it back for another try.*

## The safety design

This is the part I care most about, and it lives in code, not in a prompt.

- The model only writes CAD code. It has no access to the printer, and its OpenSCAD can import only the one reference file the portal hands it.
- Approve and print work only from a logged-in web session. The agent API token can submit ideas, send feedback, and read status. No API route approves or prints.
- Starting a print needs the plate-is-clear box ticked, the printer reporting a startable state, and the door closed. One print at a time, and a queued job never starts itself.
- Passwords are hashed, forms carry a CSRF token, and no ports are opened to the internet.

The keychain screenshot at the top shows the review step: the local model wrote the tag from a one-line request with my initials, and I can send it back with feedback, reject it, or approve it.

![The Print it card, saying a person approves the preview and confirms the plate is clear before anything prints](../demos/print-portal-approval-note.png)

*The print card on a catalog item. It says I still check the preview and approve it, then confirm the plate is clear, before anything prints.*

## Keeping the designer in check

I didn't trust a good-looking preview, so the pipeline checks its own work. The spec step turns a request into millimeters, piece counts, and a "not included" list, and my numbers win over typical ones. After rendering, the portal checks size against the spec, piece count, and whether a requested through-hole is really enclosed. The model then looks at its own previews and may revise once or twice, but a revision that breaks a check the earlier version passed is rejected. Render errors go back to the model with hints for the two OpenSCAD mistakes it keeps making.

Two other pieces came from watching it fail. One is a reference library of 12 known-good designs matched into the first prompt. The other is a bench of 23 request cases (20 at the last full run), scored from geometry rather than by eye: does it render, sit on the bed, match the expected size, have the right piece count and holes. The last full run, on December 8, scored 102 of 103 checks and 19 of 20 cases perfect, up from 47 of 59 at the November 30 baseline. Cases were added along the way, so that isn't a like-for-like curve. The bench was tuned against by the people who wrote it. Two weak spots remain: adding holes to an uploaded model, and a keychain's engraved text.

## Color

The model designs in a single color. Color is added afterwards, by the portal, and that is where most of the later work went. The printer is a toolchanger with four material slots, each feeding its own toolhead, so a color in the portal is a slot.

- Separate pieces can each pick a color, and a plate with two or more colors becomes one multi-color job.
- A color 3MF keeps the colors its designer gave its parts. The portal reads them from the file and prints one object with a filament per part.
- "Add colors" on a catalog item makes a color version of it, either cut into bands by height or with an outer skin in one color and the inside in another.
- The approve form and the 3D view show the chosen colors before anything is sliced.

![The What's loaded page listing the color in each of four material slots](../demos/print-portal-whats-loaded.png)

*The "What's loaded" page: the color in each of the printer's four material slots.*

Having the AI designer produce color regions itself is not built.

The prime tower was my call. I asked why a toolchanger needs one at all, so the portal first made the tower a per-job choice. On December 11 I compared a tag printed with the tower and one without and could barely tell them apart. I then had a harder test run: two black tags with white letters inlaid flush, a color swap on every layer, and the tower off. Both came out clean, so the tower is now off by default. Tall prints with an idle color are still unproven. One slicer option ("tower only on layers with swaps") doesn't work on this printer: I watched the nozzle stay at print height after a tool change, extruding the whole tower in mid-air into a tangle, so I had it removed.

## What went wrong, and what I changed

- **The dice tower.** The model alone went 0 of 3: it hollowed the tower after adding ramps, or made ramps that blocked the chute. The fix was to stop asking it to draw that part and give it a parametric block to call. The first real print showed the ramp gap was too tight, because a tumbling cube is wider than its edge, so the default gap was widened. The notes don't record a reprint, and d20 dice are untested.
- **A color model that printed as one color.** A color 3MF from Thingiverse became a one-color job. I had to approve it just to find out it had no colors. That led to reading part colors out of such files and showing colors before approval. Color painted onto triangles in the slicer is still not read.
- **An outage and a frozen watcher.** On December 10 to 11, a restart while a camera stream was open left an orphaned process, and the printer looked offline. The fix was a bounded shutdown and a wrapper that exits if its parent disappears. On December 11 a phone-notification timeout silenced the printer watcher and left a finished job stuck at "printing". The fix was time limits on printer status calls and closing a job whose finish the portal missed.
- **A time-lapse that recorded nothing.** On December 14 I found that prints started from the portal recorded no time-lapse, because the recorder stopped on its first status check. I recorded that day's print with a helper script instead. The recorder is fixed, and the flow test now checks that it is still running after a print starts.
- **Brims and supports.** The slicer's automatic brim welded a multi-part print into one sheet, so the portal now picks a narrow brim unless a part is tall and thin. Supports are a per-job switch.

## Who did what

Claude wrote the code, in Claude Code sessions on the Mac that start from a handoff file. The working agreements in that file are mine: be direct, never guess a config key or a measurement, nothing destructive without asking, and never start a real print without a person confirming. Keeping approval in the web UI and out of the agent API is my rule. The repo is about 5,000 lines of Python plus about 1,600 lines of tests.

Also built: a camera page, phone notifications for finished, failed, and paused prints, a catalog that packs multi-part kits across plates, a can-sell filter for the licenses of items taken from Thingiverse, and a time-lapse of each print.

![The job page after a print, with its time-lapse video](../demos/print-portal-timelapse-job-page.png)

*The job page after the pen cup finished. It reads "From the catalog" because the cup is a catalog item. Claude designed it in OpenSCAD at my direction, with my approval. The time-lapse video is below it. The page warns that the model's mesh isn't watertight; it printed as-is.*

## Project notes

- One of the printer's four material slots wouldn't feed until December 13. All four work now.
- Not built yet: a phone notification when a design draft is ready for review.

*Limitations: one printer, one machine, two user accounts. The printer library I use says support for this model isn't hardware-verified by its maintainers. The project notes record that it works here.*
