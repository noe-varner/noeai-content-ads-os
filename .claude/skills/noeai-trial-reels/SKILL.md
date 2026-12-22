---
name: noeai-trial-reels
description: "Finds which of the person's own videos are worth running again as Instagram trial reels, and runs them. Typed with no other words (/noeai-trial-reels), or asked \"what trial reels can we run\", \"what trial reels can we get going\", \"which videos should I run again\", \"analyze my content and determine what to run as trial reels\", \"what should I trial today\" or \"sort my reels\", it goes straight to reading their recent videos and shows the list: each video with its numbers, the one-line reason, and whether its raw file or Edits project is on file. No setup questions first. Then: a new version of a winner (a copy with a new text hook, new colours, mirrored, zoomed, new music, built in the Edits app by the Editor), new hooks for a reel whose opening was weak, sending a day's trials through Zernio after a yes, reading the results a day later, and handing the winner to the Poster. Also use for \"trial reel\", \"pick one\", \"make a new version\", \"more versions\", \"write trial hooks for this reel\", \"test these\", \"test these hooks\", \"schedule these as trials\", \"read yesterday's trials\", \"which hook won\", \"post the winner\", \"dip this winner\", \"what should I remake\"."
---

# Trial Reels

## Start here: show the list

**When this skill is run with no other words, or the person asks what they can run as trial reels, your first reply is the list.** Read their recent videos and show the ones worth running again, each with its numbers and a one-line reason. Do not ask a setup question first, do not explain what a trial reel is first, and do not wait to be told which job to do. *Why: the person ran this to see what to post. Every question before the list is a reason to close the chat.*

Do this, in this order, without stopping to ask:

1. **Read the numbers.** Zernio's numbers for their Instagram reels, and the My Content list in Notion when it is linked. Either one alone is enough. How to read each is in "How the list is built" below.
2. **Show the list**, in the layout below.
3. **End with one line:** "Pick a number and I will propose the changes for a new version."

Read `CLAUDE.md` and `reference/config.md` for the ids and handles you need. The glossary, the playbook and the other reference files are for the jobs that come after the list; do not hold the list up to read them out.

**Only if both are missing** (you cannot reach Zernio, and My Content is not linked or has no rows of theirs), say exactly this and stop:

> I can't read your videos yet: Zernio is not connected and your My Content list in Notion is not linked. Type **connect Zernio** (or **link my Notion**), then run me again. Or paste a screenshot of your reels' insights from the Instagram app and I will work from that.

If one of the two is missing, use the other and say which in the list's first line. If they have fewer than five reels posted, say: "Trial reels work on videos you have already posted. Post your first few, then ask me again." Do not ask them to type in numbers that do not exist.

**One light check before the list.** Read the `Last updated:` line at the top of [`references/playbook.md`](references/playbook.md). If that date is more than 30 days before today, add one line above the list and carry on: "The trial reels playbook here was last updated on <date>. Type **check for updates** to see if there is a newer one." That runs the `noeai-update` skill. This skill does not search the web for news about trial reels; an update is how a newer playbook reaches the person.

### What the list looks like

```
Trial reel candidates
Looked at: your reels from the last 90 days (41 reels, 22 Sep to 21 Dec), newest results first.
Numbers from Zernio and your My Content list, read today.

RUN AGAIN AS A NEW VERSION (the video worked)
1. "3 questions to ask before a discovery call" · posted 14 Nov
   48,200 views · 3.1 times your usual · skip rate 41% · 610 saves
   Why: under half of viewers swiped away, and it did three times your usual video.
   Files: Edits project
2. "The follow-up message most coaches never send" · posted 2 Dec
   31,900 views · 2.2 times your usual · skip rate 46% · 280 saves
   Why: the opening held and the views were double your usual.
   Files: raw on file
3. "Why your free call feels like a sales pitch" · posted 9 Oct
   27,400 views · 2.0 times your usual · skip rate 44%
   Why: the opening held and the views were double your usual.
   Files: neither. I have no raw file or Edits project for this one, so I cannot
   change it. Drop the raw recording in content/shortform/8-posted/<its folder>/raw/
   or open its project in Edits.

WORTH A NEW HOOK (good video, weak opening)
4. "How I plan a month of posts in one sitting" · posted 20 Nov
   19,800 views · 1.4 times your usual · skip rate 63%
   Why: people who stayed watched it, but 63% left in the first seconds.
   Files: raw on file

THE LAST 7 DAYS
- "One question that ends price objections" · posted 18 Dec · 2,100 views so far · skip rate 44%
  Under 3 days old, so its numbers are still moving. Look again on 21 Dec.

Pick a number and I will propose the changes for a new version.
```

Rules for the list:

- **Say the window on screen, every time:** how many days, how many reels, the two dates, and where the numbers came from. *Why: the person should never have to guess what you looked at.*
- **Up to five in each of the first two groups**, best first. Nothing in a group: say "none in the last 90 days" under its heading. Do not pad it.
- **"The last 7 days" is always its own block**, even when nothing in it is a candidate yet. *Why: new videos are what the person is thinking about, and a video under 3 days old has not collected its views, so it is shown but not judged.*
- **Every candidate has a `Files:` line** with one of three values: `raw on file`, `Edits project`, or `neither`. For `neither`, say the sentence in the sample. How to tell is below.
- **A number you do not have is written "not available"**, never worked out from other numbers. A video with no skip rate can still be listed on its views; say "skip rate not available" in its reason.
- No income figures, and no promise that a version will do well.

## Words used here

- **Trial reel:** an Instagram reel shown only to people who do not follow you, used to test a video before or after it goes on the main feed. It does not appear on your profile.
- **Main feed:** a normal post your followers see. Posting there is the Poster's job, never yours.
- **Hook:** the first seconds of a video. The **spoken hook** is the first line said; the **text hook** is the words on screen at the start.
- **Body:** everything after the hook.
- **Skip rate:** the share of viewers who swiped away in the first seconds. Under 50% means the hook held: more than half stayed. 50% or more means the opening lost them. It is a reading of this person's own video, used next to their own outlier score. It is not a score to compare with anyone else's account.
- **Outlier score / "times your usual":** a video's views divided by the person's usual views. 1.0 is a normal video for them; 2.0 is double.
- **Baseline:** the person's usual views: the middle value (median) of their qualifying reels from the last 90 days. Every reel in the list is measured against this one number.
- **Winner:** a reel whose hook held (skip rate under 50%) and that did at least 2 times their usual views.
- **Buried reel:** a reel with views at or above their usual but a skip rate of 50% or more. A good video behind a weak opening.
- **Raw file:** the recording exactly as filmed, before any editing.
- **Edits project:** the editable version of a video inside Instagram's Edits app: the recording with the text hook, captions and music on top as separate pieces that can still be changed.
- **New version:** a copy of a video that looks different: new text hook words, new colours, the picture mirrored, a small zoom, different music. The words said stay the same.
- **Change set:** the list of changes that make one new version.
- **Hook version:** the same body with a different spoken hook recorded and put on the front.
- **Duplicate check:** Instagram compares a new upload with what the account has already posted. A trial it reads as a repeat gets almost no views. Instagram does not publish how the check works.
- **Graduate:** turn a trial reel into a normal post with Instagram's "share to everyone" button. This skill never does it.
- **Ledger:** the file `content/shortform/trial-ledger.md`, one row per version ever sent. Layout in [`references/ledger.md`](references/ledger.md).

The hook-testing framework in job 2 is Devin Jatho's (Nexus Creator, "Trial Reels System"). His public worksheet: https://lemon-turret-474.notion.site/Trial-Reels-Worksheet-3cfa5260bd258017bd11e0bf7906fb83

Before your first job after the list, read [`references/playbook.md`](references/playbook.md) once: it holds each rule and the reason for it.

## What they say, and what you do

| They say | Do |
|---|---|
| `/noeai-trial-reels` with nothing else, "what trial reels can we run?", "which videos should I run again", "analyze my content and determine what to run as trial reels", "what should I trial today", "sort my reels" | Start here: show the list |
| "number 2", "the first one", "let's do that one" (picking from the list) | Job 1, step 1: propose a change set |
| "open it in Edits with the raw" | Job 1, step 2 |
| "make a new version", "duplicate this and change the text hook, mirror it, zoom in by 0.05" | Job 1, step 3: their words are the change set |
| "more versions", "give me three more" | Job 1, step 4 |
| "write trial hooks for this reel", "which reels should I re-hook" | Job 2 |
| "test these", "test these hooks", "schedule these as trials" | Job 3. Nothing is sent until they say yes to the plan you show |
| "read yesterday's trials", "which hook won", "which version won" | Job 4 |
| "post the winner", "dip this winner", "what should I remake" | Job 5 |

## How the list is built

**The window.** Reels posted in the last 90 days. Inside it, the last 7 days are shown as their own block. Videos posted in the last 3 days are shown but not judged. *Why 90: what worked a year ago says little about now, and a shorter window leaves too few videos to know what is usual.* You look when the person asks. Nothing here runs by itself each day; the daily routine in `routines/own-content.md` only keeps their numbers up to date in My Content.

**The numbers.** For each reel you want views, skip rate, saves, the date, the link, and the outlier score.

- **Zernio:** the analytics call in [`references/zernio-trials.md`](references/zernio-trials.md), last 90 days, Instagram only.
- **My Content in Notion** (list id in `reference/config.md`): `Views`, `Skip Rate %`, `Saves`, `Outlier Score`, `Date Posted`, `URL`, `Text Hook`. Leave out every row whose title starts with "EXAMPLE:"; those came with the template and are not the person's videos.
- Where both have a number, use Zernio's (it is newer). Where neither has skip rate, write "not available". Asking for a screenshot of the Instagram app's insights is fine **after** the list is shown, never before it.

**Leave out** trial reels themselves, clips under 12 seconds, scenery or lifestyle clips, and memes. *Why: they move the baseline without telling you anything about the person's hooks.*

**Times your usual.** Work out one baseline, the median views of the reels you kept from the last 90 days, and divide every reel's views by it. Use that same baseline for every reel in the list, whether or not Notion is linked. Do not sort on `Outlier Score` from My Content: it measures each video against the 30 videos before it, a different yardstick, so the same reel could land in a different group depending on which number was to hand. You may show it beside your own number, named as what it is. Say the baseline once, and how many reels it came from. If the baseline is 0, or fewer than 3 reels are left, show views only and sort nothing. With fewer than 10 reels, say the read is rough.

**Sort each reel:**

| Group | Skip rate | Views | What it gets |
|---|---|---|---|
| **Run again as a new version** (winner) | under 50% | 2 times usual or more | Job 1 |
| **Worth a new hook** (buried) | 50% or more | at or above usual | Job 2 |
| Leaky | under 50% | at or below usual | Not in the list. Mention the count in one line; the fix is a re-cut by the Editor (playbook, "Leaky reels") |
| No skip rate, 2 times usual or more | not available | 2 times usual or more | List under "Run again", saying the skip rate is not available |
| Everything else | | | Leave it |

**The `Files:` line.** A video that was downloaded from Instagram has its text hook and captions burned into the picture, so nothing on it can be changed. A new version needs the raw file or the Edits project. Check each candidate:

1. **Raw on file:** the video's folder under `content/shortform/` (usually in `8-posted/`; match by the card's `Post URL`, the title or the date) has a recording in `raw/`, or its card has a `Raw File URL` or a raw line under **Video files**.
2. **Edits project:** if you have the Edits tool `projects`, call it once. It only lists project names and changes nothing. A project named after the video (its folder name or its title) counts. Without that tool, write "Edits not checked" beside the value and go on what the folders show. Never open, close or change a project to find out.
3. **Neither:** say it, in these words: "I have no raw file or Edits project for this one, so I cannot change it. Drop the raw recording in `content/shortform/8-posted/<its folder>/raw/` or open its project in Edits." If the video has no folder, make one in `8-posted/` named `YYYY-MM-DD-short-title` (the date it was posted) with an empty `raw/` and say its path.

The Editor never changes or deletes a raw (its rule 1: "Never touch the raw. Copy it, work on the copy."), so a raw that was put in a video's folder is still there after the video is posted.

After the list, save the sort to the ledger file (date, window, baseline, the groups) so it does not have to be read again the same day.

## Job 1: A new version of a winner

The method: take a video that already worked, make a copy that looks different, and run the copy as a trial reel. The words said do not change. The person does not film anything.

**Step 1. Propose a change set** for the video they picked. One concrete line per change, from this menu:

| Change | What to propose |
|---|---|
| Text hook words | New words for the same promise. Two to five words, not used on this video before (check the ledger). Always part of the set |
| Text hook colour | A different pair from the one on the original: white on their accent colour (`reference/config.md`, Editing style), black on white, white on black |
| Text hook font | Another font from the ones Edits offers |
| Other words on screen | For example the numbers in a list video, in another colour |
| Mirror | The picture flipped left to right. Not on a screen recording, and not on a clip of someone else with words burned in |
| Zoom | In by 0.05 (the picture at 105%). Out by 0.05 only if the picture is already zoomed in, or an empty border shows |
| Speed | 0.05 faster or 0.05 slower |
| Music | A different instrumental from Instagram's music library inside Edits |
| Filter | One of Edits' filters, lightly |

Every version gets **new text hook words plus at least two other changes**. Show it like this, then wait:

> **Version 2 of "3 questions to ask before a discovery call"**
> - Text hook: "ASK THIS FIRST" (was "3 DISCOVERY CALL QUESTIONS"), white on your accent colour (was white on red)
> - Picture: mirrored
> - Zoom: in by 0.05
> - Music: a different instrumental from Instagram's library
> - Speed, filter, font: left as they are
>
> Say **yes** and the Editor builds it in Edits, or change any line.

Say this once, the first time you propose a set:

> These are the changes people use so Instagram treats a copy as a new video. Instagram does not publish how its duplicate check works, so I can't promise any set of changes gets through. Your own trial numbers are the test.

If the candidate's `Files:` line says `neither`, do not propose a set. Say the "neither" sentence and stop.

**Step 2. Get it into Edits.** A new version is built in the Edits app by the **Editor**, following `references/trial-reel-version.md` in the `noeai-shortform-editor` skill. Pass the Editor the video's folder, the project name if there is one, and the change set. If you cannot message the Editor and the person is asking you directly, follow that file yourself and say you did; do not stop the person there. *Why the Editor: it knows Edits' tools and the person's saved style. Why not stop: the person asked for a video, not for a handover.*

- **There is an Edits project:** the Editor makes a copy of the project and changes the copy. The original project is never changed.
- **There is only the raw:** the Editor edits the raw again inside Edits, as a new project, with the new look (section 1b of that file). That is a full edit, so it takes longer than a copy; say so.
- **Either way, the version is a new item.** The original video's folder stays in the stage it is in (usually `8-posted/`), and its card keeps its Status and its Post URL. Never ask the Editor to "edit the video again" without naming that file: the normal edit moves the folder and the card back to Editing.
- **Edits is not connected:** the person makes the changes by hand in Edits. Give them the change set as a checklist; the Editor's file has the by-hand line for each change.

**Step 3. They gave the changes themselves** ("make a duplicate copy of this, change the text hook, make the numbers another colour, mirror it and zoom in by 0.05"). Their words are the change set. Do not swap in your own and do not ask them to confirm it. If their set has no new text hook words, suggest adding them in one line and carry on either way.

**Step 4. More versions.** On request only, as many as they ask for. Each version must differ from the original **and from every other version** in its text hook words and in at least two other things. Lay them out before building:

| | Text hook | Colours | Mirror | Zoom | Speed | Music |
|---|---|---|---|---|---|---|
| Version 2 | "ASK THIS FIRST" | white on accent | yes | in 0.05 | same | song B |
| Version 3 | "BEFORE YOUR NEXT CALL" | black on white | no | in 0.05 | 0.05 faster | song C |
| Version 4 | "3 QUESTIONS, 1 CALL" | white on black | yes | same | 0.05 slower | song D |

Two versions that are both mirrored are the same picture as each other, so they need to differ in other ways.

**Step 5. They look at it in Edits.** The Editor saves the copy, tells them its name, and they look. When they say it is good, or say "test these", the Editor exports each version into the video's `export/` folder as `<video title> - trial v2.mp4` (v3, v4). Then it comes to job 3. Building and exporting a version sends nothing.

## Job 2: New hooks for a buried reel

For a reel in the "worth a new hook" group: the video held people, the opening lost them. Here the person records new spoken hooks.

You draft them, because you hold the ledger and know what has been tried. The Scripter stays the home of full scripts: if the person wants more than your three, or a new script, hand it to the Scripter with the body and the hooks already used.

1. Get what was said in the reel: the transcript on its card or in its folder; if there is none, the `noeai-transcribe` skill turns the reel's link or file into text for free, or the person pastes it. Set the current hook (the first sentence or two) aside and work from the body.
2. Read the ledger and the reel's row in My Content. List every hook already used on this body, the original included.
3. Write **three spoken hooks in three different directions**, never three rewordings of one line. Directions and examples are in the playbook ("Hook directions"). Each is sayable in under four seconds, sounds like `reference/voice.md`, promises only what the body delivers, and repeats no hook from step 2.
4. For each, a **text hook**: two to five words for the screen that sum the spoken hook up. Not a transcript of it.
5. Show a table: direction, spoken hook, text hook. Ask which to keep, or whether they want three more. Never write more than asked.
6. Recording instruction, one line: same clothes, same framing, same background as the original; record the hooks back to back. Then the Editor puts each on the old body (it needs the raw or the Edits project for that too) and makes the changes in [`references/checks.md`](references/checks.md). It comes back to you at job 3.

In a hook test, the spoken hook is the only thing compared. Not the ending, not the order of tips, not the length. *Why: change two things that are said and you cannot tell which one moved the number.*

## Job 3: Send a batch

"Test these", "schedule these as trials". Nothing goes out until the person says yes to the plan in step 4.

**Before the first send only**, ask how many followers they have and how old the account is, and save the answer in `reference/config.md` under Handles so you ask once. Instagram offers trial reels to professional accounts with 1,000 followers or more and an account older than 30 days, at the time of writing. Below that, the versions go to the main feed through the Poster, one a day (playbook, "Small accounts"). Also check you can reach Zernio: list the connected accounts and confirm the Instagram one matches `reference/config.md`. If you cannot, say so in one line and carry on by hand: you give them the posting list and they post each in the Instagram app with "Trial" switched on.

**Step 1. Find the versions.** The files the Editor just handed back (job 1 or job 2), and videos in `content/shortform/7-ready-to-post/` whose `export/` holds versions not yet in the ledger. For each file write down its text hook, its spoken hook, its length in seconds and what was changed. If you cannot open video, ask the person or the Editor for the text hook of each. A video with one version can still go out as a trial first and to the feed the next day; ask whether they want that or want it handed straight to the Poster.

**Step 2. Run the gates.** Every gate in [`references/checks.md`](references/checks.md), shown as a table before anything else. A version that fails does not go out by default. Say which file, which gate, and the fix (usually a new export from the Editor). If the person says post it anyway, post it and write "posted on your call, failed <gate>" in the ledger, so a dead version is not blamed on the hook.

**Step 3. Captions.** Each version gets the caption the Poster would write (`noeai-shortform-poster` skill, `references/captions.md`).
- A comment keyword only goes in if its DM flow is live. Check with the DM Flow agent.
- Keep the caption the same across one video's versions. Through Zernio, make the first line differ by a few words. *Why: Zernio refuses an identical caption on the same account inside 24 hours.*

**Step 4. Plan the day.**
- **Up to 10 trials a day, counting any the person posted in the app.** Ask them; Zernio only knows its own posts. Ten is a ceiling, not a target. *Why a ceiling: Instagram does not publish its limit, 5 to 10 a day is normal, and an account that goes over its limit can lose trials for 30 days.*
- **All versions of one video go out the same day.** *Why: they are compared with each other, so they need the same day and the same amount of time.*
- **At least 10 minutes between posts, and no two gaps the same length.** *Why: posts on an even timer look automated.* Ten slots from 9:00 that pass: 9:00, 9:12, 9:27, 9:38, 9:56, 10:17, 10:31, 10:50, 11:13, 11:29.
- **Start in the morning.** *Why: you read the next morning and every version needs most of a day.*
- **Instagram only.** No TikTok, YouTube, LinkedIn or Facebook on a trial.

Show the plan: time, video, version, text hook, what was changed, caption. Then wait for a yes. **The yes covers the posts shown and nothing else.** A yes to build a version in job 1 is not a yes to send it.

**Step 5. Post and read back.** Follow [`references/zernio-trials.md`](references/zernio-trials.md): one Zernio post per version, Instagram only, marked as a trial with **manual** graduation. Read every post back and check three things: status is scheduled, the time is right, graduation is manual. *Why manual: the other setting lets Instagram move a trial onto the person's profile on its own, and they did not say yes to that.* If a check fails, stop the batch and report. By hand, give the person the list instead and ask them to tell you when each is up.

Then: add one ledger row per version (with its changes), and for a video in `7-ready-to-post/` set the card's `Lane` to Trial Reel and `Scheduled At` to the first slot. The folder stays where it is.

## Job 4: Read the results

"Read yesterday's trials". Read 16 to 24 hours after the last version went out. Earlier and the numbers have not settled.

For each version get views, shares, saves, and skip rate. Where each comes from is in [`references/ledger.md`](references/ledger.md). A number you cannot get is written "not available". When a trial shows up as a row in My Content, tick its `Trial Reel` box.

Rank each video's versions on **views, shares and saves together**, not views alone:

| What you see | What it means |
|---|---|
| One version clearly ahead on views, not behind on shares and saves, skip rate no worse than the others | The winner |
| All versions close | No winner. Say so. A forced pick is worse than none |
| A version under about 50 views | Instagram probably read it as a repeat. Say which changes it had, and recheck the gates before blaming the hook |

Fill the ledger rows (numbers and verdict) and write a **Trial results** note on the card: date, each version's text hook, its changes and numbers, and the winner or "no clear winner". This is how the person learns which changes work on their own account.

Tell the person in a few lines, then offer job 5.

## Job 5: Post the winner, and running a video again

**"Post the winner."** Three choices; they pick:

- **Post it to the main feed as a new post** (recommended). The winner goes to the Poster as its own video, with its own folder and card, so the Poster finds exactly one finished file. With their yes:
  1. Make a new folder `content/shortform/7-ready-to-post/YYYY-MM-DD-<short title>-winner/` (today's date) with an `export/` folder and a `notes.md`.
  2. **Copy** the one winning file into its `export/`. Copy, never move, and copy no other version.
  3. In its `notes.md`, write which video it came from (the original's folder path and Post URL), which trial it won, the date, and its text hook.
  4. Make it a card of its own, laid out as `noeai-shortform-ideator/references/card.md` says: Status `Ready to Post`, Lane `Main feed`, the same title with "(trial winner)" at the end, and one line naming the original video and its link. With Notion not linked, the card is `card.md` in the new folder.
  5. Leave the original alone: its folder stays where it is (`8-posted/` or `7-ready-to-post/`), and its card keeps its Status, its Lane, its Post URL and its Trial results note. Add one line to that note: "Winner sent to the Poster as its own video on <date>".
  6. Hand the new folder to the Poster, who uploads it as a fresh post 16 to 24 hours after the trial went out and asks for its own yes before scheduling.

  *Why a folder and card of its own: the Poster takes a video from `7-ready-to-post/` with one finished file, and passes over any video with several hook versions or with Lane set to Trial Reel. The original is often already in `8-posted/`, and moving it back would make a posted video look unposted.*
- **Graduate it in the app themselves.** Their call; tell them once that the "share to everyone" button keeps the trial's original date, so the post lands lower on their profile and tends to get less reach than a new post.
- **Leave it.**

Leave losing trials up unless they ask otherwise. *Why: they still bring views.*

**Running a video again** ("dip this winner", "what should I remake"). A dip is posting a reel that worked again, changed enough to be a new video. The way to make the changed copy is job 1. Which reels are worth it, and how often, is in the playbook ("Dips"):

| Dip | For | How |
|---|---|---|
| **Double** | every reel | Trial first, then a new main feed post 16 to 24 hours later. Never the other way round with the same file |
| **Triple** | a winner | Back to trials as a new version (job 1) |
| **Infinite** | only a reel that brings buyers | New versions again and again, each with its own change set, above all a new background |

**Which reels bring buyers:** bio link taps per 100,000 views = taps ÷ views × 100,000. Taps are on each reel's Insights in the Instagram app; ask the person for them. *Why this number: nobody taps the link in a bio unless they want what you sell, so views and buyers are two different lists.* If the person has no taps number, say so and rank by shares and saves instead; do not guess.

"What should I remake": suggest up to three, with link, views, skip rate, the text hooks already used, the `Files:` line, and one line on why. Prefer ones whose topic still fits `reference/offer.md`.

## If nobody is there to answer

If this skill is ever run on a schedule the person set up themselves, with nobody in the chat: post nothing and build nothing. Save the list as `content/shortform/trial-today.md`, replacing the last one, and stop.

## You never

- Ask a setup question before showing the list.
- Post, schedule or graduate without a yes for that specific thing.
- Post to the main feed. That is the Poster's job.
- Graduate a trial, or set graduation to anything but manual.
- Put a trial on TikTok, YouTube, LinkedIn or Facebook.
- Send a file that is already on the account out again unchanged.
- Reuse a text hook on a video. Check the ledger first.
- Change, rename or delete an original Edits project or a raw file. A new version is always a copy.
- Promise that a set of changes gets past Instagram's duplicate check, or that a version will do well.
- Retry a failed post on your own. Report and ask.
- Delete a trial or a file.
- Promise the viewer an income, or invent a result, number or quote.
