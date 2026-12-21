# The whole edit inside Edits

Use this when the person gives you a raw recording and types **edit this in the Edits app**. The cut, the zooms, the captions, the text hook and the music are all done in Instagram's Edits app on their Mac. There is no ChatCut step. ("Finish it in Edits" is different: that is captions, text hook and music on a cut they already approved, `finish-in-edits.md`.)

Everything here was run on a Mac in December 2026 against Edits' own tools. What was not run is listed in the last section; treat it as unknown.

**Words used here**
- **Automation server**: the switch inside Edits (their name → Automation) that lets you work in the app. Its tools have plain names like `newProject` and `splitAt`.
- **Clip**: one piece of the recording on the timeline. Splitting a clip makes two.
- **Ripple**: when a piece is removed or made longer, everything after it slides along so no hole is left.
- **Take**: one attempt at saying a line. A **retake** is the same line said again.
- **Punch-in**: the picture made slightly bigger for one sentence, so a cut between two sentences looks deliberate.
- **Review copy**: the file `vN-review.mp4` in the video's `export/` folder, the one the person watches.

## 0. Can you reach Edits?

Call `appState`. An answer means Edits is open and connected. No Edits tools, or no answer, or they only have Edits on a phone: say this one line and stop until they answer.

> I can't reach Edits from this chat (it needs Edits open on a Mac with its automation server switched on), so I can't edit inside it. I can do the same edit in ChatCut right now instead. Want that?

A yes: `SKILL.md` from step 3. To connect Edits instead, they type **connect Edits**.

If `appState` says the screen is `editor`, a project of theirs is open. Call `title`, then `saveProject`, and tell them: "You had '<name>' open in Edits. I saved it, and I'm opening a new project for this video." *Why: making a new project closes the one on screen.* Never delete, rename or change a project you did not make.

## 1. Start the video

Do `SKILL.md` step 1 (the folder to `5-editing/`, the card to **Editing**, read the card and the "Raw intake" section of `notes.md`) and read `## Editing style` in `reference/config.md`. Rules 1 to 8 and 10 in `SKILL.md` apply here unchanged. Rule 9 does not: on this path everything is in Edits.

## 2. New project, and the raw

1. `newProject`, then `setTitle` with the video's folder name.
2. `addMedia` with `path` = the full path of the raw in `raw/` and `audioKind` `""`. Keep the clip `id` it returns. The raw itself is never changed: Edits only points at it.
3. `getCanvas`. A new project starts at 60 frames a second. Unless the raw was filmed at 60 (`mediaBin` with `includeReferenced` true shows its frame rate), call `setCanvas` with `aspect` `9:16` and `frameRate` 30. *Why: cuts land on whole frames of the project, and the export follows it.*

**If `addMedia` answers "Sandbox bookmark unavailable":** Edits is not allowed to read that folder. A folder inside their home folder (Movies) worked; a temporary folder did not. Copy the raw to `~/Movies/<video folder name>/`, add it from there, export there too, then copy each export back into the video's `export/` folder. Tell them in one line that you did.

## 3. Find the takes and the dead space

1. **The words.** `transcribeClip` with the clip `id`, `language` theirs (`en`), `mergeSplitWords` true. It returns every word with its start and end second, and `lines` (the sentences). It adds no captions.
2. **The takes.** Read the lines against the card's Script and the Raw intake note. A line said twice is a retake: keep the take the note names; with no note, keep the last complete one. A second opening that is on the card is a hook version, not a mistake (`SKILL.md` rule 2): keep the card's first hook for version 1. Anything not in the script that reads as a fumble or a false start goes.
3. **The silence.** `findPauses` with the clip `id`, `path` `""`, `start` 0, `duration` the raw's length, `minDuration` 0.3, `thresholdDb` -40. It returns every quiet stretch. If it returns none on a noisy recording, `audioLevels` on the clip gives the room's `noiseFloorDb`: try again with a threshold about 6 above it.
4. **Write the keep list.** Each stretch of speech you are keeping, start to end. Take the times from the pauses, not from the word times: start 0.02 s before the pause before it ends, stop 0.04 s after the pause after it begins. *Why: in testing the last word of a sentence was timed up to half a second longer than its sound. The pauses are measured from the sound itself, so they are the safe place to cut.*

## 4. Cut

1. `rippleState`. `tier1RippleEnabled` must be true. If not, `setRippleTiers` with `tier1` true, `tier2` false.
2. `splitAt` with the clip `id` and `times` = every start and end in the keep list, in one call. It answers with every piece and its start and end.
3. Select every piece you are not keeping: `selectById` with `addToSelection` false for the first, true for the rest. Then `delete` once.
4. `clips`. The pieces must run end to start with no hole (each `startTime` equals the `endTime` before it), in script order, and the total must be shorter than the raw. If a hook take was recorded after the body, the order is wrong: tell the person and ask, rather than guessing (moving a piece to the front was not tested here).
5. Listen with your tools: the last word they say must be the script's last word, whole (`SKILL.md` step 4.5).

## 5. Zooms

Only if they asked for zooms or their house edit recipe has them. A punch-in on every second or third sentence is enough.

- `setTransform` on that clip with `scale` up to 1.1, `x` 0.5, `y` (below), `allowBeyondCanvas` true, `keyframes` `clear`.
- Keep their eyes where they were: `y = 0.5 + (0.5 − e) × (scale − 1)`, where `e` is their eye line ÷ 1920. Do not use `focusX`/`focusY`: they move that point to the middle of the screen.
- A slow push instead of a jump: `setTransformKeyframes` on the clip with `[{"time":0,"scale":1,"x":0.5,"y":0.5},{"time":<clip length>,"scale":1.08,"x":0.5,"y":<y>}]`. Times count from the start of that clip.
- Never more than 10% (`setup-and-style.md`: a 1080p video goes soft).

## 6. Voice, captions, text hook, music

- **Voice (optional, say you did it):** if their voice sounds roomy or noisy, `setSound` on each kept clip with `volumeDb` 0, `reduceNoise` 50, `enhanceVoice` 50. It is set per clip, so do every one.
- **Captions, text hook, music:** `finish-in-edits.md` section 1 (the text hook words) and section 2, steps 2 to 4, in this same project. Generate captions only after the cut, so they hold only the words that stayed. If Instagram's music fails to load, that section says what to do.

## 7. Check, then the review copy

1. `frameSheet` with `id` `""`, `path` `""`, `times` = one second from each part of the video (the hook, each punch-in, the last second), `columns` 4, `cellWidth` 270. Look for: the text hook on two lines, captions under the chin, the zoom where you put it, nothing over their eyes. Fix first.
2. `saveProject`.
3. `setExportSettings` with all six: `resolution` `1080x1920`, `resolutionType` `HD`, `aspectRatio` `nineBySixteen`, `quality` `high`, `frameRate` the project's, `dynamicRange` `sdr`. *Why: left alone, Edits has exported a taller, odd-sized file.*
4. `export` with `path` = the video's `export/` folder plus `v1-review.mp4`. It answers "ok" straight away, before the file exists. Call `exportStatus` every few seconds until `state` is `complete`. A `state` that starts with `error` means nothing was saved: a permission error is the folder problem in section 2.
5. Move the folder to `6-review/`, set the card to **Review**, and make the review page from that file: `review-page.md`. For `--beats`, use the start second of each part from `elements`.

What you say:

> Your cut is ready to review: `<url>`. I cut it inside Edits: <raw length> down to <cut length>, with captions, your text hook and music. The project is "<name>" in your Edits app if you want to look there too. Pin your notes, then type **notes are in**, or **approved**.

## 8. Notes are in

Read the notes as `review-page.md` section 3 says. Make every fix in the **same Edits project** (`openProject` by its name if it is not the one on screen), never in a new one.

- **"Cut off too short, add a second":** `clips` with `rangeStart`/`rangeEnd` around the note's time to find the piece, then `trim` with its `id`, `side` `right` (the end of the piece; `left` for its start) and `deltaSeconds` -1. A negative number makes it longer, a positive one shorter. Everything after it slides along: the later clips, their captions, any graphic. The music grows or shrinks to the new length by itself.
- **The time you added back has words in it:** the captions do not know them. `deleteCaptions`, generate again and restyle (`finish-in-edits.md` step 2).
- **"Cut this pause":** `splitAt` at its two ends, select the middle piece, `delete`.
- Words, size or place of the hook or captions: change that element (`editText`, `editCaption`, and the tools in `finish-in-edits.md`).

Then section 7 again with `v2-review.mp4`, and the same page, same link.

## 9. Approved

The Edits project is already the finished video. Read it back first (`elements`): if they changed anything in Edits themselves, their change wins. Then `finish-in-edits.md` section 3 (the three files, exported from this project) and section 4 (the card and the move). Nothing is posted.

**Another hook version:** only after approval, and only for hook takes that exist in the raw. Run this path again in a new project named `<video folder name> hook2`.

## 10. A graphic on this video

ChatCut's built-in graphics do not exist here. A HyperFrames graphic can be placed over the video in Edits as a `.mov` file: the skill `noeai-motion-graphics`, `references/hyperframes.md`, "Put it on the video in Edits". Storyboard first, as always (`SKILL.md` rule 8).

## What was run, and what was not

**Run and working** (a 28-second vertical test recording with two long pauses and one repeated sentence): the transcript, the pause list, fourteen splits in one call, one ripple delete of eight pieces (28.0 s down to 12.3 s, no holes), a punch-in and a slow push, the voice settings, captions holding only the kept words, the text hook, a song from Instagram's library at a set volume, the frame check, and an export that measured 1080 × 1920, 30 frames a second. Then one second added back at a cut and a second export (13.3 s), with captions and music following.

**Not run: do not promise these**
- A real phone recording with room noise (the test voice was computer-made, in silence).
- A workspace folder in Documents, Desktop or a cloud folder: only Movies and a temporary folder were tried.
- Moving a piece to a different place in the order.
- Generating captions a second time after a fix.
- A second hook version as its own project.
- Whether the voice settings change the sound enough to hear.
