# "Edit it like this example"

The person gives you two things: a **reference** (a finished video whose editing they like) and their own **raw** (their unedited recording). You study how the reference was edited, write that down as a short **edit recipe**, get a yes, and then edit their raw that way.

Use this any time a second video or a link is given as a look to copy, whatever the words. They do not have to say "edit it like this". All of these start it: "edit this like this video", "make mine look like this", "copy this editing style", "I want it to look like this type of edit", "download this example and study exactly how he's editing, then do the same with me", "get all the graphics and the playbook from this one", or a second video dropped next to their raw.

If they have saved recipes in `reference/editing/recipes/` and name one ("edit it like my podcast one"), read that recipe and go straight to step 3's question with it: there is nothing new to study.

**Words used here**
- **Reference**: the example video. It is only ever studied. It never goes on the timeline.
- **Edit recipe**: one page that says how the reference was edited: how fast it cuts, how it opens, when it zooms, what appears on screen, how the captions look, what you hear, how it ends.
- **Cut**: the picture jumps from one shot to the next.
- **Punch-in**: a cut to the same shot, a little bigger. It looks like a quick zoom.
- **Overlay**: anything placed on top of the picture: a card, a screenshot, a logo, a title.
- **B-roll**: footage shown instead of the speaker while they keep talking (a screen recording, a product, their hands).
- **House style**: a recipe the person saved, so every later video is edited that way without being asked.

## What you copy, and what you never copy

You copy **how it was edited**: the pace, the framing changes, where and when things appear, how the captions behave, whether there is music, how it ends.

You never copy **what is in it**:
- not the other creator's words, script, hook line or caption text
- not their footage, screenshots, b-roll, face or voice
- not their logo, handle or brand colours
- not their music or any sound taken out of their file
- not their on-screen claims, results or numbers

*Why: a style is free to learn from. Someone's words, face, footage and numbers are theirs, and a number that was true for them is a made-up result when it appears in your person's video.* Every word and number on screen comes from the person's own card and raw. Colours come from their `## Editing style` in `reference/config.md`, not from the reference.

If they ask you to reuse the reference's footage, words or numbers, say no in one line, say why, and offer the same structure with their own.

## Step 1. Get both files

1. **The raw** is in the video folder's `raw/`, as always (SKILL.md step 1).
2. **Make the ChatCut project for this video first,** exactly as SKILL.md step 3 says (one project per video), and keep the projectId it returns. If the video already has its project, use that one. Pass that projectId on every call below. *Why first: ChatCut puts a download into whichever project a call names, or the one that happens to be open. With no project made yet, the example would land in a different video's project, or fail because nothing is open.*
3. **The reference** is a file or a link. It goes into that same project, once.
   - **A file**: copy it into the video folder as `reference/<name>.mp4`, then put it in the project with `push_asset`: `folder` `Assets/Reference`, `skipTranscription` true, `mediaPoolVisibility` `hidden`.
   - **A link**: bring it in with ChatCut's own downloader, `import_url`, with this video's projectId (action `start` with the `url`, `directory` set to the full path of the video folder's `reference/`, and `folder` set to `Assets/Reference`; then action `wait` with the task id it returns). Nothing needs installing: it is part of ChatCut. When it finishes, check with `browse_assets` that the file is in this project under `Assets/Reference`, and use that asset. Do not add it a second time with `push_asset`.
   - **The link will not download** (Instagram and TikTok often refuse anyone who is not signed in): do not ask for a password and do not try another way round. Ask the person to save the video to their computer (on a phone: screen-record it, then send it to the Mac) and drop the file in.

   *Why skip the transcript: you are studying the picture, not the words, and it keeps their example off ChatCut's cloud transcription. Why hidden: it stays out of the person's media list, so it cannot be dragged into the edit by mistake. A reference brought in from a link may show in their media list; tell them it is the example and not part of their video.*

A reference longer than about 90 seconds: ask which part they mean, and study that part.

## Step 2. Study the reference frame by frame

**Look at the frames. Do not describe it from memory of what videos like this usually do, and do not judge it from a handful of stills.** *Why: the thing that makes an edit feel a certain way is usually small and fast: a half-second repeat, a title that changes on every cut, a zoom on one word. A few stills miss all of it.*

Do these in order. Each one fills lines of the recipe.

**a. The cuts.** `detect_scene_cuts` with `assetId` = the reference. It returns `cutSeconds` (when each cut happens) and `shots` (each stretch between cuts, with its start and end).
- Cuts per video and **average seconds per cut** = the video's length divided by the number of shots. Also note the shortest and longest shot, and whether the pace changes (fast at the start, slower in the middle).
- If it finds very few cuts in a video that clearly has more, run it again with `threshold` 0.15. A jump cut between two takes of the same person in the same spot changes very little of the picture, so it can slip under the normal setting.
- It also returns `activityWindows`: stretches where the picture changes without a hard cut (a slow zoom, a slide). Note them.

**b. What each cut is.** For every cut, the result gives `inspectAssetArguments`: the last frame before the cut and the first frame after. Pass them to `inspect_asset` and look at the pair. Sort each cut into one of these:
- **jump cut**: same shot, same size (a pause was removed)
- **punch-in / punch-out**: same shot, bigger or smaller. Estimate how much (110%? 130%?)
- **new shot**: a different angle or place
- **b-roll or screen**: the speaker is replaced by something else
- **repeat**: the same snippet again. Compare the first frame of each shot with the first frames of earlier shots; if two are the same, the editor repeated a clip on purpose, and that repetition is part of the style.

**c. The first 3 seconds.** `inspect_asset` with `range` 0 to 3,000,000 (microseconds) and `sourceInterval` 125,000 (a frame every eighth of a second). Write what is on screen at the very first frame, and every change after it with its time: when a title appears, when the first cut or zoom lands, when the first overlay arrives, when the title leaves.

**d. The rest, one shot at a time.** `detect_scene_cuts` also returns `inspectAssetBatches`: one frame from the middle of every shot. Pass each batch to `inspect_asset`. For every overlay, note: what kind it is (card, screenshot, logo, list, number, sticker), where it sits (top, chest height, full screen, a side), roughly how long it stays, and how it arrives (pops in, slides, hard cut). Where something arrives or leaves between two of these frames, look closer with a short `range` and `sourceInterval` 100,000.

**e. The captions.** Find a 2 to 3 second stretch of talking and read it at `sourceInterval` 100,000. Note:
- **position**: how far down the frame (as a fraction: 0.55 means just over halfway)
- **size**: small, medium or large against the frame width
- **words at a time**: count the words on each caption card (one, two to three, a full line)
- **look**: colour, outline or box, capitals or not
- **highlight**: does one word change colour or grow as it is said?

For an exact position or colour, read one frame alone (`sourceTimes` with one time): a single frame comes back with coordinates you can measure, and `samples` with a small `box` returns the exact colour in that box.

**f. The sound.** You cannot hear the video. `detect_beats` with `assetId` = the reference: a steady list of beats means there is probably music; none means probably no music, or something soft. Then ask the person the two things you cannot know: "Is there music under it? Are there sound effects on the cuts, like a whoosh or a click?" Write their answer in the recipe and mark it as theirs.

**g. The ending.** Read the last 2 seconds the same way as the first 3. How does it stop: on the last word, on a "follow" card, on a freeze, by looping back to the first frame?

## Step 3. Write the recipe and get a yes

Save it as `edit-recipe.md` in the video's folder. Keep it to one page, plain words, with the times you measured. Use this shape:

```
# Edit recipe
Studied from: <file name or link>, <length> seconds, on <date>

1. Pace: <n> cuts, one about every <x> seconds (shortest <a>, longest <b>). <pace changes>
2. First 3 seconds: <what is on screen at frame one, then each change with its time>
3. Framing: <punch-ins: how big, how often, on what kind of moment>
4. Overlays: <kind, where on screen, how long, how they arrive>
5. Captions: <position, size, words at a time, look, highlight>
6. B-roll and screens: <how often, how long, full screen or in a box>
7. Sound: <music yes/no; sound effects on cuts> (from the person / from beat detection)
8. Ending: <how it stops>

What I will not copy: their words, footage, face, logo, music, claims and numbers.
What I cannot match: <each thing, and what you will do instead>
What I need from you: <screenshots or footage of your own, one line each>
```

**Fill "What I cannot match" honestly, before they ask.** Common ones:
- a font you cannot identify or that costs money: use their saved caption and hook fonts
- b-roll, a second camera angle or screen recordings they did not film: leave those moments on the speaker, or ask for the footage
- a pace faster than their raw allows: a raw with long sentences cannot be cut every second without cutting words. Say what pace their raw can reach
- an effect that needs paid generation in ChatCut (generated video, images, voices, music): you never use those without the price and a yes for that one job (`setup-and-style.md`)
- a caption highlight Edits does not offer in their style
- anything placed where Instagram's own buttons and text will cover it, or over the eyes: you move it into their image boxes and say so

Then show them the recipe in the chat and ask: **"This is how that video is edited. Edit yours this way? Tell me anything to change or leave out."** Do not cut anything until they say yes. *Why: reading a page takes them a minute. Re-doing an edit built on a misreading takes much longer.* Write their changes into `edit-recipe.md`.

## Step 4. Apply it to their raw

Follow SKILL.md from step 4. The recipe replaces the format choice in step 2 and decides what goes on top. All the rules there still hold: never touch the raw, one version until approved, the storyboard before graphics, nothing over the eyes, no captions or text hook or music in ChatCut.

| Recipe line | How you do it |
|---|---|
| Pace | The dead-space cut first (SKILL.md step 4): it is what makes their take fast, and it never cuts inside a word. Then compare their average seconds per cut with the recipe. If theirs is slower, add punch-ins at sentence starts until something changes about as often as in the reference. Never remove words to hit a number. |
| First 3 seconds | Rebuild the same order of events on their spoken hook: what is on screen from the first frame, when the first change lands. The words are theirs (the card's hook). The text hook itself still goes on in Edits; note its timing for that step. |
| "Me in the lower third" | Two different things share this name; look at the example to see which. **(a) A name bar:** a bar near the bottom with their name and what they do. Build it with the `lower-third` graphic in `noeai-motion-graphics`, in their words and colours, once near the start. **(b) The speaker small, in the bottom part of the frame,** with a background and graphics filling the space above: put a `backdrop.jsx` graphic on a track under the camera's, then make the camera clip smaller and move it down (`edit_item` with `width`, `left`, `top`; read the clip with `inspect_item` first). Keep their eyes clear of the captions. If the example does not settle it, ask: "Do you mean a name bar at the bottom, or you shown smaller in the bottom of the frame with graphics above?" |
| Framing | A punch-in is a cut: split the V1 clip at that frame (`split_item`) and make the next piece bigger, centred on the face (`edit_item`; read one item with `inspect_item` first to see its size and position fields). Stay at or under 120%: more than that goes soft on a phone recording. Check the frame before and after each one. |
| Overlays | Build them with the graphics in `noeai-motion-graphics` (`references/chatcut-graphics.md` there), in their colours, each one starting on the word it shows. Put them in the two image boxes from their `## Editing style`, even if the reference put them somewhere else. List them first and get a yes (SKILL.md rule 8). |
| Captions | Written down now, applied in Edits (`finish-in-edits.md` section 2): position, size, words at a time, highlight. Their saved caption font stays unless they ask to change it. |
| B-roll and screens | Only their own footage, screenshots or screen recordings. Ask for what the recipe needs, one line each. What they do not have, leave out and say so. |
| Sound | Music is chosen in Edits from Instagram's library, as always. Never take sound out of the reference file. For sound effects on cuts, ChatCut has a free built-in library: `browse_library` with `category` `sound-effects` and a `query` such as "whoosh", then `edit_item` adds `{type:"audio", assetId:"library:sound:<id>", startFrame:<the cut's frame>}`. Keep them quiet under the voice. |
| Ending | Build the same kind of ending with their own last line. The last word they say stays whole. |

Then check it as SKILL.md step 6 says, and add one more check: put your cut's numbers next to the recipe's (cuts, seconds per cut, time of the first change) and say in two lines where it matches and where it does not. Review, Edits and the three files follow as normal.

When you hand over the review copy, repeat the "What I cannot match" list in one or two lines, so they are not left guessing why something looks different.

## Step 5. Offer to make it their house style

After they approve the edit, ask once: **"Want me to edit every video this way from now on?"**

On yes:
1. Copy the recipe to `reference/house-edit-recipe.md`. Remove anything that was only true of this one video (its length, its list of screenshots).
2. In `reference/config.md`, under `## Editing style`, set the line `- House edit recipe: reference/house-edit-recipe.md`.

If they would rather keep it as one recipe among several ("save this as my podcast look"), save it by name in `reference/editing/recipes/` instead (`save-to-skill.md`) and leave the house style line alone.

From then on, when that line is filled in, read the recipe before every edit and apply it without asking again. A new "edit it like this" for one video wins for that video only. They can change or clear the house style any time by telling you.

## If ChatCut is not connected

You cannot study the reference without it: the cuts and frames come from ChatCut. Say so in one line, point them to the Editor lesson in `apps/`, and offer the by-hand version: they tell you what they like about the example in their own words, you write that as the recipe, and it waits until ChatCut is connected.
