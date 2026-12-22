# Folders, the candidates file and the card

## The recording's folder

One folder per long recording: `content/longform/YYYY-MM-DD-short-title/`. The date is the day it was recorded, or today if nobody knows. It never moves; it is the record of what was found in that recording.

```
content/longform/2026-03-04-march-group-call/
  source/         the recording itself
  transcript/     transcript.txt (with times) and transcript.json (every word with its time)
  clips/          previews for watching, and frames/ with the still pictures you checked
    rough/        the rough cuts of the clips the person picked: <id>-<short-name>.mp4 (and -r2 after a note)
    review/       clips.json (what is on the review page), review.json (the page's link), page/ (the page's files)
  videos/         longer videos cut from it, 16:9: <l1>-<short-title>.mp4
  candidates.md   everything below
```

## candidates.md

One file per recording. Add to it on a later pass; never start it again from nothing, or the earlier picks and reasons are lost.

```
# Clips from: <title of the recording>
Review page: <the link, once there is one>

## This recording
- Recorded: <date>   Length: <h:mm>
- Source: <file name in source/, and the link it came from if any>
- Whose it is: <theirs / they were a guest on [show], host said yes on <date>>
- On screen: <what the frames showed: face all through / shared screen from 0:34 / sound only>

## Other people in it
Asked on <date>.
- <who: "about 12 members of the group", "my guest Sam", "nobody">: agreed to be posted? <yes / no / not sure>. How: <their answer, as they said it>

## Candidates (pass of <date>)

### 1. <the moment in a few plain words>   <score> of <points scored>
- In → out: 0:41:12.4 → 0:41:58.0 (46 s)   [second range, if any]
- Kind: idea / proof
- Opening line: "<word for word>"
- Text hook options: "<...>" / "<...>" / "<...>"
- Why: <one sentence tied to evidence>
- Score: opening line 28/35 (<reason>), customer fit 16/20 (<reason>), proven topic not scored (<reason>), specifics 8/10, holds together 8/10, one strong line 4/5
- Heads up: <none / what and where>
- Status: offered / cut (round 1) / approved / denied: <their note> / sent to the Editor → content/shortform/5-editing/<folder> / dropped: <their reason> / held: needs <whose> permission

<the exact words between in and out, as readable prose>

## Not offered
- 0:12:30 <moment>: failed "stands alone" (needs the story from ten minutes earlier)

## Testimonials
### T1. <who, or "not sure who">   High / Medium / Low
- In → out, the exact words, what result they credit and to what
- Permission: needed, for <a post / an ad> | yes, <date>, for <use>, as told by <the person> | no, <date>

## Longer videos in here
### L1. <working title>
- Start → end: 0:04:50 → 0:11:10 (6 min 20 s)   [second range, if any]
- What it covers: <one line>
- Why it is complete by itself: <how it opens, where it finishes>
- Heads up: <none / what and where>
- Status: offered / cut → videos/<file> / approved / denied: <their note> / held: needs <whose> permission
```

On a call the candidates are headed `### Q4. <the question>`: the number is the order the question was asked, and it never changes.

## A clip sent to the Editor: the video folder

Each clip the person tells you to send (step 10 of `SKILL.md`) becomes a normal short-form video, already at the Editing stage. Not before: a clip that was only cut, or only approved on the review page, stays in the recording's folder.

```
content/shortform/5-editing/YYYY-MM-DD-short-title/     (today's date)
  raw/      <short-title>-rough.mp4   the rough cut, copied from the recording's clips/rough/
  export/   empty, for the Editor
  notes.md
```

`notes.md` holds what the Editor needs and cannot see in the file:

```
# <the clip in a few plain words>
- Card: <link, or "no card: Notion not linked">
- Clipped from: content/longform/<recording folder>/source/<file>
- Ranges in the full recording: 0:41:12.4 → 0:41:58.0 [, second range]   (where the clip came from. The rough cut keeps about a quarter of a second of extra time around each. These are not times in the rough cut, which starts at 0)
- Picture: <wide 16:9, face on the left third / shared screen, no face / sound only>
- Opening line: "<word for word>"
- Text hook options: "<...>" / "<...>" / "<...>"   (picked: <the one they chose, if they chose>)
- Cover or cut before posting: <nothing / the attendee tiles top right all through / the name said at 0:14>
- Permission: <only the person is in it / [who] agreed, as recorded in the recording's candidates.md>
- From the review page: <"approved" and any note that is editing work, in their words / "not reviewed on a page">
- The rough cut in `raw/` is the Editor's raw: edit the whole file, and count any further trim from its own start (0). Only to move a cut point outward, go back to the full recording at the ranges above.

## Words
<the clip's exact words>
```

If there is no cutting tool, `raw/` stays empty and the first line of `notes.md` says: "Not cut yet: cut the ranges below from the full recording."

## The card

Skip this whole section if `reference/config.md` says `Linked: no` under Notion: write `card.md` in the video folder instead (the fields as a short list, then the page below), and tell the person the clip is not on a card yet.

Find the Content Pipeline list by its id in `reference/config.md`. Use whatever Notion connection the person's app has. Make the card from the list's default template, **New video** (if your Notion tool cannot apply a template, open the template, copy its layout into the new card and fill it in). Never edit the template. Never touch rows that start with "EXAMPLE:" or the "START HERE" row.

### Fields

Read the list's own dropdown choices first. Set a dropdown only to a choice that is already there. Never add a choice.

| Field | Value |
|---|---|
| Title | The clip in a few plain words |
| Status | Editing |
| Lane | `Clip` if that choice exists. If not, `Main feed`. If neither exists, leave it empty and tell the person |
| Format | Only if the clip plainly has the shape of one of the choices (a list, a story, a question and answer). Otherwise leave it empty. *Why: a wrong format sends the Editor to the wrong layout* |
| Topic | The customer problem it speaks to, in a few words |
| Raw File URL | The link the recording came from, only if it came from a link. A place on the computer is not a link: leave the field empty and rely on `notes.md` |
| Text Hook | Only if the person chose one of the options. Otherwise leave it empty |

Leave every other field for the agent that owns it.

### The page

Keep the template's headings exactly as they are. You fill **Idea**, **Scripting** and the first lines of **Editing**. *Why Scripting: a clip was never scripted, so its "script" is the words already said. The Editor reads this section to know what the video says.*

```
## Video files
(leave for the Editor)
## Idea
**Topic:** what the clip is about, in one line
**Format:** the format, or "clip: no set format"
**Clipped from:** <recording title>, <date>, 0:41:12 → 0:41:58
**Kind:** idea / proof
**Why this one:** the one-sentence why, and the score with what was not scored
## Prep
(nothing: the clip is already recorded)
## Scripting
**Spoken hook:** "<the opening line, word for word>"
**Text hook options:** "<...>" / "<...>" / "<...>"
### Script
The clip's exact words, one sentence per line. Already recorded: do not rewrite.
## Editing
**Rough cut:** content/shortform/5-editing/<folder>/raw/<file>
**Picture:** <wide 16:9, face on the left / shared screen / sound only>
**Cover or cut before posting:** <nothing / what and where>
**Permission:** <only the person is in it / who agreed and when>
```

### Read it back

After making or changing a card, fetch the page again and check: the sections you wrote say what you meant, the sections around them still hold their content, and Status says Editing while the folder is in `5-editing/`. Do not report a card as done before this check.

## Who moves what

You make the folder in `5-editing/` and the card at Editing in the same step, at the hand-off. From there the Editor owns both. You never move a video to another stage. Longer videos stay in the recording's `videos/` folder and get no short-form folder or card.
