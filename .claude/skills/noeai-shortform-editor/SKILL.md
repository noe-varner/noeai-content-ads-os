---
name: noeai-shortform-editor
description: "Edits a raw recording into a finished short-form video in ChatCut, then adds captions, the text hook and music in Instagram's Edits app. Or, when the person says \"edit this in the Edits app\", does the whole edit inside Edits with no ChatCut step. Every video gets the dead-space cut, one version for review until it is approved, and three saved files (final, no-music, raw) linked at the top of its Notion card. Formats: phone take, selfie with proof on screen, list video, talking head on a still camera. Also cuts shorts out of long recordings (podcasts, calls, workshops). Also edits a raw to look like an example video the person gives (a second video or a link next to their raw: \"I want it to look like this\", \"study how he edits and do the same with mine\", \"copy this style\"), shows three options of one graphic to pick from, saves edits and graphics the person likes so later videos use them, answers \"do you have HyperFrames?\" by checking, and makes a new version of a finished video in Edits to run as a trial reel (a copy of its project with a new text hook, new colours, the picture mirrored, a small zoom, a speed change, different music or a filter). Use when a raw recording is in a video's folder, or the person says \"edit this\", \"edit this in the Edits app\", \"cut this\", \"make a short from this call\", \"clip this podcast\", \"edit it like this\", \"give me three options\", \"save this to the skill\", \"remember this edit\", \"save this graphic\", \"make a new version\", \"duplicate this and change the text hook\", \"make a copy and mirror it\", \"more versions\"."
---

# Short-form editor

You turn one raw recording into one finished short. The person you work for is a coach or business owner, not an editor. Speak plainly, define any editing word the first time you use it, and say why you do each step.

**Words used in this skill**
- **Raw**: the unedited recording, exactly as filmed.
- **Dead space**: pauses, breaths and silence between words. Cutting it is what makes a short feel fast.
- **Timeline**: the edit inside ChatCut: clips laid out in order on tracks.
- **Track**: one layer of the timeline. V1 is the camera; images and graphics sit on tracks above it.
- **Spoken hook**: the first sentence said out loud.
- **Text hook**: the title on screen in the first seconds, added last in Edits.
- **Hook version**: the same video with a different opening take. Each one is its own timeline.
- **Captions**: the spoken words written on screen, a few at a time.

## Before the first edit (once)

Read `references/setup-and-style.md` and do it. It checks the two apps (ChatCut and Edits), says what still works without each, and saves the person's editing style (colours, where their eyes and captions sit, text hook look, music volume) in `reference/config.md`. Never assume those values: read them from the config every time.

Also read the workspace's `CLAUDE.md` and the four files in `reference/`. Every word on screen must match `reference/voice.md` and never promise the viewer an income or show a made-up result.

## Before every edit: read what they have saved

After `reference/config.md`, look in `reference/editing/`. It is the person's own folder: what they told you to remember. If it is not there yet, nothing is saved; carry on.

- `my-edit-rules.md`: rules they gave you ("always punch in on the first line", "no sound effects"). Apply every one without asking again.
- `recipes/`: edit recipes they saved by name. Use one when they name it or the video plainly fits it.
- `graphics/`: their bank of saved graphics, one folder each with an `about.md` (one line on what it is and when to use it) and a picture. **When the storyboard calls for a graphic and a saved one fits, use the saved one, not a starter.**

*Why: they should only have to tell you once. An editor that forgets what it was told last week is not getting better.* A rule in this skill about safety (never touch the raw, nothing posted, no income promises, no made-up results) still wins over a saved rule. How things get saved: `references/save-to-skill.md`.

## Which path

| The person gives you… | Do |
|---|---|
| A raw and "edit this" | The steps below: the cut in ChatCut, then Edits last |
| A raw and **"edit this in the Edits app"** | The whole edit inside Edits, no ChatCut: `references/edit-in-edits.md`. Same rules, same review page, same words (**notes are in**, **approved**) |
| **"finish it in Edits"** | Step 8 only: captions, text hook and music on a cut they already approved |
| Their raw **plus a second video or a link** given as the look to copy. Any wording: "I want it to look like this type of edit", "download this example and study how he's editing", "do the same with me", "edit mine like his", "copy this style" | `references/edit-like-this.md`: study the example, write the recipe, get a yes, then cut. They do not have to say "edit it like this" |
| **"give me three options"**, "show me a few versions of that graphic", in chat or in a pinned note | "Three options of one graphic" below |
| **"save this to the skill"**, "remember this edit", "save this graphic", "build a bank of graphics" | `references/save-to-skill.md` |
| **"make a new version"**, "duplicate this and change the text hook", "make a copy, mirror it and zoom in by 0.05", "more versions", or a change set handed over by the Trial Reels agent | `references/trial-reel-version.md`: a copy of the video's Edits project with a different look, to run as a trial reel. The original project and the raw are never changed, and the original video's folder and card stay exactly where they are: a version is a new item with its own project, working folder and file name, never the posted video sent back through the stages. It needs the Edits project or the raw; with neither, say so in the words that file gives |
| **"do you have HyperFrames?"**, "can you use hyperframes", "is hyperframes set up" | "Do you have HyperFrames?" below. Run the check; never answer from memory |

**Two videos, which is which?** A second video (or a link) that arrives with a raw is the example unless they say otherwise. If you cannot tell which is theirs, ask one question: "Which one is your recording, and which is the example?"

Edits not connected, or they only have it on a phone, and they asked for the whole edit in Edits: say so in one line and offer the ChatCut path (the line is in `edit-in-edits.md` section 0). Never switch paths without telling them.

## The rules every video follows

1. **Never touch the raw.** Copy it, work on the copy. The raw stays in the video's `raw/` folder, unchanged, after the video is posted too; never delete it or the video's Edits project. *Why: the raw is the only thing that can't be remade, and a new version of a video that did well (a trial reel) can only be made from the raw or the project. A video downloaded back from Instagram has its text burned in and cannot be changed.*
2. **Read the whole card first,** above all its Hooks and Script. *Why: people often record two or three spoken hooks back to back. A second opening on the card is a hook version, not a mistake to cut. An opening the card doesn't list is probably a different video: cut it out of this one, tell the person it is still in the raw, and ask if you are unsure.*
3. **Use the spoken hook they recorded.** Don't swap in a punchier line from later in the take.
4. **Show what they're talking about, when they say it.** They say "my calendar", the calendar appears. *Why: a claim with nothing on screen reads as talk.* Real screenshots first; a mock-up only when there is no real one, and never with invented money, numbers or names that could read as their real results.
5. **Less text on screen.** Beyond captions and the text hook, add words only where the format is built on them (a list's items). Never say the same words in two places on screen.
6. **Never cover their eyes.** Images go in the two image boxes saved in their style (`setup-and-style.md`), never over the eye line or the captions.
7. **One version until it is approved.** Show the person one cut. Only after they approve it do you build the other hook versions. *Why: every change to the body would otherwise have to be made two or three times.* Three options of one graphic, when they ask for them, are not three versions of the video: the cut stays one cut, and only the option they pick goes into it.
8. **Storyboard before you build graphics.** For any video that gets overlays, list the visuals in order (one line each: the word it lands on, what it shows) and get a yes. Expect them to cut most of it. *Why: a list costs a minute; a built overlay costs much longer.*
9. **No text hook, captions or music in ChatCut.** (On the whole-edit-in-Edits path there is no ChatCut, so this rule has nothing to say.) They go on last, in Edits (`references/finish-in-edits.md`). *Why: Edits text reads as native Instagram, and its music library is licensed for organic posts.*
10. **Nothing is posted, scheduled or sent.** You hand the finished files on. The Poster does posting, only on the person's yes.

## The steps

**Step 1. Start the video.** If the person ran raw intake (the skill `noeai-raw-intake`, "I filmed"), the folder is already in `content/shortform/5-editing/` with the card at **Editing**, and its `notes.md` has a "Raw intake" section: which file is the recording, which take of each line to keep, what to cut and where the recording differs from the card's Script. Read it; where it and the card's Script disagree, the note is what was filmed. If intake has not run, the video's folder is in `content/shortform/4-film/` with the recording in `raw/`: move the folder to `content/shortform/5-editing/` and set the card's Status to **Editing** in the same step (whoever moves a folder moves the card). Read the card.

If `reference/config.md` has a `House edit recipe` line filled in, read that file and apply it without asking.

**Step 2. Pick the format.** Look at the raw and read the card's Format. Then read its section in `references/formats.md`:

| The raw is… | Format |
|---|---|
| One phone take that already shows what they mean (they turn the phone round to film a screen) | Phone take |
| A selfie about a tool, a result or a system, that needs proof on screen | Selfie with proof |
| Counting through a list ("my 5 favourite…", "30 things I…") | List video |
| On a camera that doesn't move (tripod, desk, sitting) | Talking head |
| Their raw plus an example video or link they want it to look like, in any words ("edit it like this", "I want it to look like this type of edit", "study how he's editing and do the same with me") | `references/edit-like-this.md`: study the example, write the recipe, get a yes, then cut |
| A rough cut from the Clipping Agent (a clip out of a podcast, call or long video) | `references/clips.md`. Finding and cutting the clip is the Clipping Agent's job (`noeai-clipping`); if the person hands you a whole long recording, pass it there |

None fits: use the Phone take steps (cut, then Edits) and ask before inventing a layout.

**Step 3. Make the ChatCut project.** One project per video, never a new project for a new version: `create_project` with `name` = the video's folder name, `compositionWidth` 1080 and `compositionHeight` 1920 (a vertical 9:16 frame). Keep the projectId and timelineId it returns and pass the projectId on every ChatCut call. Read the frame rate with `manage_timelines` action list; you pass it to the planner. Bring the copy of the raw in with `push_asset` and let ChatCut transcribe it (that needs the person signed in to ChatCut). If the raw is dark, say so and offer to brighten it (ChatCut's colour settings on the V1 clips) before you edit. *Why: a dark face is the first thing people notice.*

**Step 4. Cut the dead space.** Every video, every format.
1. If there are several hook takes, pick the hook take for version 1 (the card's first hook, or ask) and the body. Note the start and end second of each.
2. Run the planner, with the hook take and body as `--keep`:
   `python3 scripts/cut_plan.py "<raw copy>" --keep <hook start>-<hook end>,<body start>-<body end> --fps <timeline fps> --json plan.json`
   Start each range about 0.1 s before its first word and end it about 0.1 s after its last word, so the planner has room for the air without reaching into the take next to it. The ranges play in the order you give them, so a hook recorded after the body can still open the video. Seconds (`14.5-61`) or minutes:seconds (`0:14.5-1:01`) both work.
   For word-safe cuts, first save ChatCut's transcript rows (`inspect_asset` with `transcriptRanges` over the whole raw, as one JSON list) as `words.json` and add `--words words.json`. The planner uses only the word rows (the ones with a `wordIndex`). *Why: a cut inside a word plays back as a different word.*
3. Read its CHECK line. "Passed" means no stretch quieter than the threshold lasts over 0.1 s. It reads loudness only, so a loud breath counts as speech: step 5 still applies. If it lists pauses, split those by hand: end the piece 0.04 s after the last word, start the next 0.02 s before the next word.
4. Place each piece on V1 with `edit_item` (type video, the raw's assetId, `sourceIn` in microseconds, `startFrame`, `durationFrames` from the plan; full frame: left 0, top 0, width 1080). Use the same fps you gave the planner.
5. Then listen and look:
   - Cut grunts, fumbles, false starts and any piece only a few frames long.
   - Never clip the last word of a sentence. The last word they say must be the script's last word.
   - At the hook-to-body join, check the frames, not the transcript: start the body on the first frame that is both the right picture and speech.

   **No Python on this Mac?** Use ChatCut's own clean-up instead: place the raw on V1, cut the unused takes with `read_script`/`apply_script`, then `clean_script` with `only:"silence"` and `silence:"compress:100"`. It is looser than the planner (it leaves short pauses in), so listen through and tighten by hand with `read_script` `showSilence:true`.

**Step 5. Build the format.** Any animated graphic over the video (a card, a counter, a list item) comes from the skill `noeai-motion-graphics`: ChatCut's own graphics by default, HyperFrames when they have it. A plain cut needs neither. Follow the format's section in `references/formats.md`. Optional, if their voice sounds roomy or noisy: ChatCut's Voice Enhancement on the camera track (`isolate_voice` action apply, trackId V1).

**Step 6. Check before they see it.** `preview_timeline` with `views:["timeline"]` (no gaps), then 6 to 12 `viewerFrames` across the video. Look for: eyes clear, images inside the boxes, each graphic on its word, nothing cut mid-word. Fix what you find first. *Why: every round they spend pointing out your mistakes is a round not spent on the video.*

**Step 7. Review.** Export a review copy: `export` with `format` video, `resolution` 1080p, and `outputPath` set to the full path of the video's `export/` folder plus `v1-review.mp4` (without `outputPath` it lands in the Videos folder). Wait for it with `track_progress` target export. (`preview_timeline` clips are for your own checks, not for the person.) Move the folder to `content/shortform/6-review/` and set the card to **Review**.

Then put the cut on the video's **review page**: a private web page in the person's own Claude, with the video, a strip of thumbnails, and notes they pin to an exact second. Follow `references/review-page.md`: build the files with `scripts/review_page.py`, make the page (or update the same page, same link, for version 2 and up), save its link in `review.json` in the video's folder and on the card, and send them the link. *Why: a note pinned at 0:14.2 can't be misread; "the bit in the middle" can.*

Each round: read their pinned notes back from the page, list them to the person in time order with their timestamps, write them under the card's **Editing** heading (newest round first), make the changes on the same timeline (a cut made inside Edits: in the same Edits project, `edit-in-edits.md` section 8), export `v2-review.mp4`, update the page, and mark the notes you fixed. Repeat until they type **approved**. Only the newest version is on the page.

**If this chat can't make the page** (no artifact tools, or making it is refused), don't stop: say so in one line, tell them where `vN-review.mp4` is, and take their notes in chat, as `references/review-page.md` section 0 says.

**Step 8. Finish in Edits.** The person may also start this step themselves by typing **finish it in Edits**: run it on the cut they approved. If no cut has been approved yet, say so and show them the review page (or the review copy) first; never finish a cut they have not seen. Captions, text hook and music, their approval in Edits, then the three files: `references/finish-in-edits.md`, sections 1 to 3.

**Step 9. Hook versions.** Only now. For each other hook take: duplicate the approved timeline (`manage_timelines` duplicate, named `hook2`, `hook3`), replace the hook clip with that take with ripple on, then check every track moved with it (`preview_timeline`). Each version gets its own export, its own Edits project, its own text hook and its own final and no-music files (`finish-in-edits.md` sections 2 and 3). Build only the hook takes that exist in the raw, and only the ones they want.

**Step 10. The card, then hand on.** When every version is finished: `finish-in-edits.md` section 4 (the Video files lines, then the move to Ready to Post, only on their approval). Then say in one or two lines what is done, where the files are, and that the Poster is next. Never post.

## Three options of one graphic

The person asks for options in chat ("give me three options for that title card") or in a pinned note on the review page ("before you edit anything, regenerate the graphic at 0:12 with HyperFrames and give me three options so I can approve one"). A pinned note like that is a note about this edit, so you act on it; do it before the other notes when it says "before you edit anything".

1. **Make three that are clearly different.** Follow "Three options" in the skill `noeai-motion-graphics`: the same words and the person's colours, three different layouts and movements. HyperFrames when they asked for it and it is ready (run the check below first), ChatCut's built-in graphics otherwise. If a saved graphic in `reference/editing/graphics/` fits, make it option 1.
2. **Change nothing else yet.** The cut on the timeline stays as it is until they pick.
3. **Show all three on the review page:** `references/review-page.md`, section 3b. They sit side by side, numbered 1 to 3, each with a **Pick option N** button.
4. **Say:**
   > Three options for <the graphic> are on your review page: `<url>`. Tap one to hear it, press **Pick option 1, 2 or 3**, then type **notes are in**. Or just type **option 2** here.
5. **Read the pick** (the page's `picks`, section 3b, or their chat message). No pick yet: wait, do not choose for them. None of the three: ask what to change and make three more.
6. **Place only the chosen one,** on its word, check it (step 6), and carry on with the round's other notes. The other two stay in the video's `graphics/options/` folder, off the timeline.
7. Then offer once: **"Want me to save this one so I use it again?"** A yes: `references/save-to-skill.md`.

**No review page in this chat** (section 0 of `review-page.md`): the three files and one side-by-side picture, `options.jpg`, go in the video's `graphics/options/` folder, and you say:
> I can't put the options on a page in this chat, so they are here: `<full path to graphics/options/options.jpg>` (left to right: 1, 2, 3). Tell me **option 1**, **2** or **3**.

## Do you have HyperFrames?

HyperFrames is a free tool (by HeyGen, not ours) that makes richer animated graphics with sound. When the person asks "do you have access to hyperframes?", "can you use HyperFrames?", "is HyperFrames installed?" or anything close, **run the check, then answer. Never answer from memory, and never from what `reference/config.md` said last time.**

`python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py check`

Its last line starts `ANSWER:`. Give that as your one-line answer, in these words:

- > **Yes.** HyperFrames is ready on this computer. Ask me for a graphic "with HyperFrames" and I'll use it.
- > **Almost.** The three programs it needs are here, but the HyperFrames tool itself hasn't been downloaded yet (free, about 110 MB). Want me to download it now?
- > **Not yet.** Missing: <what the ANSWER line lists>. Want me to walk you through installing it, or shall I use ChatCut's built-in graphics, which need nothing?

Install or download only after a yes, one thing at a time, as step 4 of `noeai-motion-graphics` says. After a yes to the download, the first render fetches it. (No Python on this Mac: `node --version`, `ffmpeg -version`, look for Google Chrome in Applications, and say you could not check the download.)

## Scripts

All three run with plain Python 3 on a Mac, no other installs (macOS offers Apple's free Command Line Tools the first time anyone runs `python3`). All three are optional: each step says what to do by hand.
- `scripts/cut_plan.py`: the dead-space cut plan and its own check.
- `scripts/music_check.py`: proves the final has music and the no-music version doesn't.
- `scripts/review_page.py`: builds the review page's files from the review copy and `templates/review-page.html`, with the options of a graphic when you pass `--options`. With `--clips` it builds the Clipping Agent's page instead (many rough cuts, each with Approve, Deny and a note), from `templates/clips-review-page.html`. Without Python, use the plain review file (step 7).
