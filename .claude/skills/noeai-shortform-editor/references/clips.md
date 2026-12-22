# Shorts from a long recording

> The Clipping Agent (`noeai-clipping`) finds, scores and rough-cuts clips, shows them to the person on its own review page, and sends you the ones they chose. You start from its rough cut in the video folder's `raw/` and its note in `notes.md`: the folder and the card already exist. When the person types **edit the new clips**, these are the folders in `content/shortform/5-editing/` whose `notes.md` has a "Clipped from" line and whose `export/` is empty. Use the parts below about finishing a clip; skip the parts about finding one.
>
> **A rough cut is its own raw.** The file in `raw/` is already cut down to the clip, so its clock starts at 0. Run `cut_plan.py` on that file with no `--keep`, so it uses all of it. The "Ranges" line in `notes.md` gives times in the long recording: they say where the clip came from, and they are not times in the rough cut. Never pass them to `--keep` on the rough cut. If you need to trim the rough cut further, give times counted from its own start (for example `--keep 0.4-44.8`).


For a podcast, a client or group call, a workshop or a long video: find the moments that work as shorts on their own, get the person's pick, then edit each pick as its own short.

**The hard part isn't cutting. It's knowing which 45 seconds out of 90 minutes will hold a stranger.** That judgment is what this file is for.

## Before you read a word

- **Whose recording is it?** Internal team meetings are never content. Calls with clients or community members are, but only with care (see "Other people" below).
- **Get the transcript.** Bring the recording into a ChatCut project and let it transcribe. On a call with two or more people, check that every speaker's words are in it. A transcript with only one side has no questions in it, and clips cut from it open mid-thought.
- **Look at a few frames.** Some call recordings show only the shared screen. If the person's face is missing from most of it, say so at the top of your list and ask whether there is a camera recording.

## 1. Find the moments

Read the whole transcript, start to end, and mark every moment that stands on its own:
- a **story** with a beginning and a payoff
- a **strong opinion** or a claim that goes against what people assume
- a **framework** ("there are three things…")
- a **specific number** (a price, a result, a count)
- a **problem, then the fix**
- a **line** quotable without anything around it

Also mark moments that already have the shape of a short: a list buried inside an answer, a before-and-after, a step-by-step.

Then check `content/research/` and their best posts on the My Content list in Notion. A moment that looks like a topic or hook that already worked for them, or for their competitors, goes up the list.

## 2. Keep only what a stranger understands

**The test: would someone who never saw the recording understand this clip and get something from it?** If not, it isn't a clip, however good it sounds. *Why: a mediocre moment that stands alone beats a brilliant one that needs context.*

## 3. Define each cut

| | How |
|---|---|
| Start | The start of a sentence. On a call, start at the **question**, not the answer: the question is what makes it make sense. But skip the question's opening filler ("So, like,…"): start on the first word that means something. |
| End | The end of a sentence, after the payoff. |
| Length | 20–60 seconds is the sweet spot; 90 seconds at most. |
| Spoken hook | The strongest line. If it isn't first, say how to restructure so it is. |
| Text hook | Three options that name the problem the clip solves, without giving the answer away. |
| Why | One sentence: why this should work (it matches a post that did well, it has a number, it's a story with a payoff). Never "it feels good". |

A clip can be a few ranges joined (keep the points, drop the tangent between them). Say each range.

**Other people.** For every candidate, write a **Heads up** line: is someone else the main speaker, is anyone else seen or named, is a private screen showing (DMs, revenue, emails, ad accounts), is a client number said out loud. Anyone else's face, name or numbers need their permission, or get cut or covered before anything is public. If someone else is the main speaker, the person decides; never quietly cut around it.

**Also say which kind it is:** an **idea** clip (a useful idea a stranger can take; works on cold viewers) or a **proof** clip (someone's results; works best on people who already know them, in ads or on a sales page).

## 4. Stop and get the pick

Never edit a clip before the person picks it, at any score. Show a table:

```
| # | Moment | In → Out | Length | Idea or proof | Why it works | Heads up |
```

Under it, each candidate's exact words between in and out, written as readable prose with the speaker's name, and with obvious transcription mistakes fixed (tool and brand names). *Why: they approve the words, not the idea of the words.*

They will cut some, stretch others and ask for more. Keep going until they pick.

## 5. Edit each pick

Each picked clip becomes its own video:
1. Make a video folder in `content/shortform/5-editing/` (`YYYY-MM-DD-short-title`), and a card on the Content Pipeline with **Lane** set to Clip, Status Editing, the Topic, and the text hook options. Copy the recording into its `raw/` (or note the source file and the range).
2. Edit it with the normal steps in SKILL.md, from step 3: one ChatCut project per clip, the dead-space cut on the picked range, cut the head filler, check, review, Edits, the three files.
   - **Working straight from the full recording** (you found the clip yourself, and the recording is the file in `raw/`): `cut_plan.py <recording> --keep <in>-<out> --fps <timeline fps>`, with the in and out times in the recording. Times can be seconds (`2472.4`), minutes:seconds (`41:12.4`) or hours:minutes:seconds (`0:41:12.4`).
   - **Working from a rough cut the Clipping Agent sent**: `cut_plan.py <the rough cut> --fps <timeline fps>`, with no `--keep`. See the note at the top of this page.
3. A wide recording (16:9) gets cropped to 9:16 with the speaker's face centred. Check a few frames: people move.

Record why they killed the ones they didn't pick, one word each, in the recording's `notes.md`. It makes the next list better.
