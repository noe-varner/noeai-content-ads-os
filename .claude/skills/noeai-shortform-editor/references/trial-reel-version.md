# A new version of a video, in Edits

Use this when the person, or the Trial Reels agent, asks for a copy of a finished video that looks different, to run as a trial reel (an Instagram reel shown only to people who do not follow you). They may say "make a new version", "duplicate this and change the text hook", "make a copy, mirror it and zoom in by 0.05", or "more versions".

The words said stay the same. Only the look changes. The original project and the raw are never changed.

**Words used here**
- **Edits project:** the editable version of a video inside Instagram's Edits app: the recording with the text hook, captions and music on top as separate pieces.
- **Change set:** the list of changes that make one new version. It comes from the person's own words or from the Trial Reels agent.
- **Camera clip:** a piece of the recording on the timeline. A cut video has several.
- **Mirror:** flip the picture left to right.
- **Element:** any one piece in the project: a camera clip, a text, a caption, the song.

## What you need, and what you say when it is missing

A video downloaded from Instagram has its text hook and captions burned into the picture, so nothing on it can be changed. You need one of these:

| You have | What you do |
|---|---|
| The video's **Edits project** | Copy the project and change the copy (sections 1 to 5) |
| Only the **raw** in the video's `raw/` folder | Edit it again inside Edits with the new look: `edit-in-edits.md`, using the change set for the text hook, colours, mirror, zoom and music. Tell them it is a full edit, so it takes longer than a copy |
| Neither | Say: "I have no raw file or Edits project for this one, so I cannot change it. Drop the raw recording in `<the video's folder>/raw/` or open its project in Edits." Then stop |

The raw is kept untouched in the video's folder (`SKILL.md`, rule 1), so for any video edited here it should still be in `raw/`.

## 0. Check Edits, and check which tools you have

1. Call `appState`. It reads and changes nothing. An answer means Edits is open and connected (the connection is named `edits`). No answer: say the one line in `edit-in-edits.md` section 0, give the person the by-hand column of the table in section 3 as a checklist, and stop.
2. **Edits offers different tools on its home screen and inside a project.** `appState` says which screen is showing (`home` or `editor`) and lists the tools available right now. Before each step, use a tool only if it is in that list or in your own tool list. Never assume one is there because this file names it. If a tool is missing, use the by-hand line for that step and tell the person which step is theirs.
3. If the screen is `editor`, a project is open. Call `title`. If it is not the video you were asked about, `saveProject` first and tell them: "You had '<name>' open in Edits. I saved it." *Why: opening another project closes the one on screen.*

## 1. Copy the project

1. Find it: `projects` lists every project by name. Match the video's folder name or title. More than one match: ask which.
2. **Make the copy.** Look in your tools for one that duplicates a **project** (its name has both "duplicate" and "project" in it, and it may only be offered on the home screen). If you are inside a project and do not see it: `saveProject`, `closeProject`, call `appState` again and look again.
   - **`duplicate` on its own is not this.** That tool copies one element on the timeline, not a project.
   - **No project-copy tool on either screen:** ask the person: "Please make a copy of '<name>' in Edits: on the home screen, open the project's menu and choose Duplicate. Tell me when it is there." Then carry on. Never make the changes in the original instead.
3. Name the copy `<project name> - v2` (v3, v4 for more): `renameProject` with the copy's `id`, or `setTitle` once it is open.
4. `openProject` the copy (pass its `id` and `name` from `projects`). Call `title` and check it is the copy before you change anything.

## 2. Read the copy

`elements` lists every piece. Write down:

- the **camera clips** (video elements on the main track) and their ids;
- the **text hook** (the text element that starts at 0 seconds), with its words;
- any other texts the change set names, for example the numbers in a list video;
- the **song** (the audio element with a title from the music library);
- whether there are captions (`captions`).

## 3. Make the changes

Do only what is in the change set. Each change, the tool, and what the person does if you do not have the tool:

| Change | Tool | By hand in Edits |
|---|---|---|
| **Text hook words** | `editText` with the text hook's `id` and the new `text`. It must still fit on two lines (`finish-in-edits.md`, section 2 step 3) | Tap the text hook, type the new words |
| **Text hook colour** | `setTextStyle` with `id` and `color` (the text). The pill behind it: `setEmphasis` with `id`, `style` `backgroundPill` and `color`. Colours come from the change set: "your accent colour" is the accent in `## Editing style` in `reference/config.md` | Tap the text hook, Style, pick the text colour and the background colour |
| **Text hook font** | `setTextFont` with `id` and `family`. Font names: `listFonts`, or `listCatalog` with `kind` `font` | Tap the text hook, Font, pick one |
| **Other words in a new colour** (for example every number) | `setTextStyle` with `color` on each of those text elements. If the numbers are words inside captions, not their own texts: `setCaptionHighlights` on each caption with the number as its `words`, then `setCaptionHighlightColor` | Tap each one and change its colour |
| **Mirror** | `setFlip` with `horizontal` true, on **every camera clip**. Never on a text, a caption or a screenshot. Check one clip with `getTransform`: it shows the mirror flag | Tap each clip, Transform, Flip |
| **Zoom in by 0.05** | On every camera clip: `getTransform` first, then `setTransform` with `scale` = its scale now plus 0.05 (1.05 on a clip that was at 1), the `x` and `y` it had, `allowBeyondCanvas` true, `keyframes` `clear`. A clip that already has a slow push (`getTransformKeyframes` returns some): use `setTransformKeyframes` with 0.05 added to every scale. Keep the total at 1.10 or under | Tap each clip, Transform, set Scale to 105% |
| **Zoom out by 0.05** | The same with minus 0.05, only on clips whose scale is 1.05 or more. On a clip at 1 it leaves an empty border: say so and skip it | The same, 95%, only if no border shows |
| **Speed up or down by 0.05** | `setSpeed` with `speed` 1.05 or 0.95 on every camera clip. Then read `elements` and `captions` again: the captions and the text hook must still sit on the words. If they do not, `deleteCaptions` and make them again (`finish-in-edits.md`, section 2 step 2) | Tap each clip, Speed, 1.05× or 0.95× |
| **Different music** | Note the old song's title. `removeMusicTrack` with the song's `id`, then read `elements`: if it is still there, `selectById` it and `delete`. Find a new one with `listMusicTracks` (`query` "instrumental", `tab` `""`, `license` `any`) or `searchMusic`, add it with `addSongToComposition` (`track` its title, `audioAssetId` from the list), and set it to their music volume with `setVolume`. A different song from the original and from every other version. Licensed music must end before 60 seconds (`finish-in-edits.md`, section 2 step 4) | Tap the music, Replace, pick an instrumental from Instagram's library |
| **A filter** | `listFilters`, then `applyFilter` with the camera clip's `id` and the `filter`, on every camera clip. Start light (`intensity` 0.3) | Tap each clip, Filters, pick one and turn it down |

**Mirror, when not to:** a screen recording (the words on the screen would read backwards) and a clip of someone else with words burned into it. Say so and offer another change instead.

**Several versions:** one copy of the project per version, each from the original, never a copy of a copy. Each version must differ from the original and from every other version in its text hook words and at least two other things. Two mirrored versions are the same picture as each other.

## 4. Check, and show them

1. `frameSheet` with `id` `""`, `path` `""`, `times` = one second from the hook, the middle and the end, `columns` 4, `cellWidth` 270. Look for: the new text hook on two lines and readable, captions the right way round, nothing over their eyes, no empty border at the edges.
2. `saveProject`.
3. Tell them, and leave the project open:

> Version 2 is in your Edits app as "<name> - v2". Changed: <each change in a few words>. Your original project is untouched. Have a look. Say **export it** or **test these** when you are happy, **more versions** for another, or tell me what to change.

Their changes win: if they move or reword something in Edits, read the project back (`elements`) before exporting and keep it.

## 5. Export, and hand back

Only after they say it is good ("export it", "test these", "looks good").

1. `setExportSettings` with all six, as `edit-in-edits.md` section 7 step 3.
2. `export` with `path` = the video's `export/` folder plus `<video title> - trial v2.mp4`. It answers "ok" straight away, even when the export then fails. Call `exportStatus` every few seconds until `state` is `complete`. A `state` that starts with `error` means nothing was saved; a permission error is the folder problem in `edit-in-edits.md` section 2.
3. Check the file is there and is not the same length in whole seconds as another version of this video, unless speed and trims were left alone on purpose.
4. Hand back to the Trial Reels agent, or say to the person, one line per version: the file's path, its text hook, and every change made. *Why: the Trial Reels agent writes the changes in its ledger, which is how the person learns which changes work on their account.*

You do not post, schedule or send. Sending a trial reel is the Trial Reels agent's job, and only after the person's yes for that send.

## What to say about Instagram's duplicate check

Say it plainly, once: these are the changes people use so Instagram treats a copy as a new video. Instagram does not publish how its check works, so no set of changes is promised to get through. The person's own trial numbers are the test.

## What was run, and what was not

**Checked against Edits' own tool list (December 2026), argument names read, not run on a project:** `appState`, `projects`, `openProject`, `closeProject`, `saveProject`, `renameProject`, `setTitle`, `title`, `elements`, `captions`, `editText`, `setTextStyle`, `setEmphasis`, `setTextFont`, `listFonts`, `listCatalog`, `setCaptionHighlights`, `setCaptionHighlightColor`, `setFlip`, `getTransform`, `setTransform`, `setTransformKeyframes`, `setSpeed`, `deleteCaptions`, `removeMusicTrack`, `selectById`, `delete`, `listMusicTracks`, `searchMusic`, `addSongToComposition`, `setVolume`, `listFilters`, `applyFilter`, `frameSheet`, `setExportSettings`, `export`, `exportStatus`.

**Not confirmed: do not promise these**
- A tool that copies a whole project. Inside a project, Edits listed none; whether the home screen offers one was not checked. That is why section 1 looks for it and has a by-hand line.
- The by-hand menu names in the table (Transform, Flip, Replace, Duplicate). Edits moves its menus between versions; if the person cannot find one, ask what they see.
- Whether captions, the text hook and the music follow a speed change by themselves.
- Whether `removeMusicTrack` removes by `id` or only the selected element.
- Whether a mirrored, zoomed or re-coloured copy is treated as new by Instagram. Only the person's own trial results can say.
