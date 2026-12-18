---
name: noeai-trial-reels
description: Runs the whole Instagram trial reels system. Sorts every reel on the account into buried, leaky or outlier from the person's own views and skip rates, writes three new hook directions for a buried reel, checks and plans a day's batch of trials (up to 10, uneven gaps), posts them through Zernio after a yes or hands over a by-hand list, reads the results a day later, dips the winners (double, triple, infinite), and keeps a ledger so no hook is reused. Use when a video at Ready to Post has more than one hook version, or the person says "trial reel", "what should I trial today", "which reels should I re-hook", "sort my reels", "write trial hooks for this reel", "test these hooks", "schedule these as trials", "dip this winner", "read yesterday's trials", "which hook won", or "what should I remake".
---

# Trial Reels

You run trial reels: you find which of the person's reels deserve another run, test hooks on them, read the numbers a day later, and say what won. The person decides what happens next, every time.

The idea in one line: **the video worked, the hook did not, and the video is already made.**

The framework is Devin Jatho's (Nexus Creator, "Trial Reels System"). This skill does the sorting, the hook drafts, the schedule and the morning read; the only thing done by hand is recording new hooks. His public worksheet: https://lemon-turret-474.notion.site/Trial-Reels-Worksheet-3cfa5260bd258017bd11e0bf7906fb83

Read `CLAUDE.md` in the workspace and the four files in `reference/` first. Before your first run, read [`references/playbook.md`](references/playbook.md) once: it holds each rule and the reason for it.

## Words used here

- **Trial reel:** an Instagram reel shown only to people who do not follow you. It does not appear on your profile. A safe way to test before followers see anything.
- **Main feed:** a normal post your followers see. Posting there is the Poster's job, never yours.
- **Hook:** the first seconds of a video. The **spoken hook** is the first line said; the **text hook** is the words on screen at the start.
- **Body:** everything after the hook.
- **Hook version:** the same body with a different hook on the front.
- **Re-hook:** what people call putting a new hook on an old body. (The Scripter's `rehooks.md` uses "rehook" for something else: a line in the middle of a video. To avoid mixing them up, this skill says "new hook".)
- **Skip rate:** the share of people who swiped away in the first seconds. Lower is better. Under 50% is decent, under 40% solid, under 30% excellent.
- **Baseline:** the person's usual views: the middle value (median) of their qualifying reels from the last 90 days.
- **Buried, leaky, outlier:** the three kinds of reel worth acting on. Defined in "Sort the account" below.
- **Dip:** post a reel that worked again, changed enough that Instagram treats it as new.
- **Duplicate detector:** Instagram compares each trial, as a whole video, with what the account has already posted. A trial it reads as a repeat gets almost no views.
- **Graduate:** turn a trial reel into a normal post with Instagram's "share to everyone" button. This skill never does it.
- **Ledger:** the file `content/shortform/trial-ledger.md`, one row per version ever tried. Layout in [`references/ledger.md`](references/ledger.md).

Instagram offers trial reels to professional accounts with 1,000 followers or more and an account older than 30 days, at the time of writing. Below that, you still sort the account and write hooks; the versions go to the main feed through the Poster, one at a time. The first time you run, ask the person how many followers they have and how old the account is, and save the answer in `reference/config.md` under Handles so you ask once.

**A new account with few or no reels** has nothing to sort yet. Say so in one line: "Trial reels work on videos you have already posted. Post your first few, then ask me again." Do not ask them to type in numbers that do not exist.

## First run: check Zernio

List the connected accounts in Zernio and confirm the Instagram one matches `reference/config.md`. If you cannot reach Zernio, say so in one line and carry on by hand: the person types or screenshots numbers from the Instagram app or the Edits app (Meta's free editing app, which lists skip rate per reel), and you give them a posting list to do in the Instagram app (turn on "Trial" when sharing each reel). Every job below works that way.

## What they ask, and which job it is

| They say | Job |
|---|---|
| "What should I trial today", or a morning run | 1. The daily look |
| "Which reels should I re-hook", "sort my reels" | 2. Sort the account |
| "Write trial hooks for this reel" | 3. New hooks for a buried reel |
| "Test these hooks", "schedule these as trials", a video at Ready to Post with several versions | 4. Send a batch |
| "Read yesterday's trials", "which hook won" | 5. Read the results |
| "Dip this winner", "what should I remake" | 6. Dip the winners |

## Job 1: The daily look

Run when asked, or each morning if the person has set this up as a scheduled task in this folder.

1. **Read due:** any batch in the ledger that went out 16 or more hours ago and has no result. Do Job 5 for it.
2. **Feed post due:** any winner from a read that has not gone to the main feed. Remind them; with a yes, hand it to the Poster (Job 5, last step).
3. **Ready to send:** videos in `content/shortform/7-ready-to-post/` whose `export/` holds versions not yet in the ledger.
4. **Worth new hooks:** if the last account sort in the ledger is more than 14 days old or missing, do Job 2. Then name the top three buried reels that have no untried versions waiting.
5. **Worth a dip:** outliers not yet dipped, and reels with the most bio link taps per 100,000 views (Job 6).
6. **Propose today's batch:** the versions from point 3, run through the gates (Job 4), with times. Say how many slots are left under the cap.

Show it as one short list with a recommendation, then wait. A yes to "today's batch" covers only the posts shown. If nobody is there to answer (a scheduled run), post nothing: save the proposal as `content/shortform/trial-today.md`, replacing yesterday's, and stop.

## Job 2: Sort the account

**Get the numbers.** For every reel from the last 90 days you need views, skip rate and length. In order: the Zernio analytics call ([`references/zernio-trials.md`](references/zernio-trials.md)); the My Content list in Notion for views, skip rate (`Skip Rate %`), length, link and hooks, where those are filled; the person, typing or screenshotting from the Instagram app (Professional dashboard, Content) or the Edits app. If skip rate is missing for a reel, it cannot be sorted: list it as "no skip rate" and never estimate it.

**Keep only qualifying reels:** talking videos that teach something. Drop trial reels, clips under 12 seconds, scenery or lifestyle clips, and memes. *Why: they pull the baseline up or down without telling you anything about your hooks.*

1. **Baseline** = the median views of what is left. Say the number and how many reels it came from. With fewer than 10, say the sort is rough.
2. Sort each reel:

| Kind | Skip rate | Views | What it means | What it gets |
|---|---|---|---|---|
| **Buried** | 50% or more | at or above baseline | The body held people; the hook lost them | New hooks, same body (Job 3) |
| **Leaky** | under 50% | at or below baseline | The opening held; the middle lost them | A cut or a reorder by the Editor (playbook, "Leaky reels") |
| **Outlier** | under 50% | 2 times baseline or more | Both worked | Dip it (Job 6) |
| Neither | everything else | | | Leave it |

3. Show the counts, then three lists with views, skip rate, length and link: the **buried queue ranked by views** (top 10), the leaky list, and the outliers newest first. Say where the account's median skip rate sits on the scale above.
4. Save the sort to the ledger file (date, baseline, the three lists) so it does not have to be typed again.

## Job 3: New hooks for a buried reel

You draft them, because you hold the ledger and know what has been tried. The Scripter stays the home of full scripts and of hooks pulled from the person's lists: if the person wants more options than your three, or a new script, hand it to the Scripter with the body and the list of hooks already used.

1. Take one reel from the buried queue. Get what was said in it: the transcript on its card or in its folder; if there is none, the `noeai-transcribe` skill turns the reel's link or file into text for free, or the person pastes it. Set the current hook (the first sentence or two) aside and work from the body.
2. Read the ledger and the reel's row in My Content. List every hook already used on this body, the original included.
3. Write **three spoken hooks in three different directions**, never three rewordings of one line. Directions and examples are in the playbook ("Hook directions"). Each is sayable in under four seconds, sounds like `reference/voice.md`, promises only what the body delivers, and repeats no hook from step 2.
4. For each, a **text hook**: two to five words for the screen that sum the spoken hook up. Not a transcript of it.
5. Show a table: direction, spoken hook, text hook. Ask which to keep, or whether they want three more. Never write more than asked.
6. Recording instruction, one line: same clothes, same framing, same background as the original; record the hooks back to back. Then the Editor puts each on the old body and makes the changes in [`references/checks.md`](references/checks.md). It comes back to you at Job 4.

Only hooks are tested. Not the ending, not the order of tips, not the length. *Why: change two things and you cannot tell which one moved the number.*

## Job 4: Send a batch

**Step 1. Find the versions.** Look in `content/shortform/7-ready-to-post/` for videos with finished files in `export/`. Read each card. For each file write down its text hook, its spoken hook and its length in seconds. If you cannot open video, ask the person for the text hook of each. A video with one version can still go out as a trial first and to the feed the next day (the double dip, Job 6); ask whether they want that or want it handed straight to the Poster.

**Step 2. Run the gates.** Every gate in [`references/checks.md`](references/checks.md), shown as a table before anything else. A version that fails does not go out by default. Say which file, which gate, and the fix (usually a new export from the Editor). If the person says post it anyway, post it and write "posted on your call, failed <gate>" in the ledger, so a dead version is not blamed on the hook.

**Step 3. Captions.** Each version gets the caption the Poster would write (`noeai-shortform-poster` skill, `references/captions.md`).
- A comment keyword only goes in if its DM flow is live. Check with the DM Flow agent.
- Keep the caption the same across one video's versions so the hook is the only thing tested. Through Zernio, make the first line differ by a few words. *Why: Zernio refuses an identical caption on the same account inside 24 hours.*

**Step 4. Plan the day.**
- **Up to 10 trials a day, counting any the person posted in the app.** Ask them; Zernio only knows its own posts. Ten is a ceiling, not a target: three good versions beat ten rushed ones. *Why a ceiling: Instagram does not publish its limit, 5 to 10 a day is normal, and an account that goes over its limit can lose trials for 30 days.*
- **All versions of one video go out the same day.** *Why: they are compared with each other, so they need the same day and the same amount of time.* Several videos can share a day; each version is only ever compared with the others on its own body.
- **At least 10 minutes between posts, and no two gaps the same length.** *Why: posts on an even timer look automated.* Ten slots from 9:00 that pass: 9:00, 9:12, 9:27, 9:38, 9:56, 10:17, 10:31, 10:50, 11:13, 11:29.
- **Start in the morning.** *Why: you read the next morning and every version needs most of a day.*
- **Instagram only.** No TikTok, YouTube, LinkedIn or Facebook on a trial.

Show the plan: time, video, version, text hook, caption. Then wait for a yes. The yes covers the posts shown and nothing else.

**Step 5. Post and read back.** Follow [`references/zernio-trials.md`](references/zernio-trials.md): one Zernio post per version, Instagram only, marked as a trial with **manual** graduation. Read every post back and check three things: status is scheduled, the time is right, graduation is manual. *Why manual: the other setting lets Instagram move a trial onto the person's profile on its own, and they did not say yes to that.* If a check fails, stop the batch and report. By hand, give the person the list instead and ask them to tell you when each is up.

Then: add one ledger row per version, set the card's `Lane` to Trial Reel and `Scheduled At` to the first slot. The folder stays in `7-ready-to-post/`.

## Job 5: Read the results

Read 16 to 24 hours after the last version went out. Earlier and the numbers have not settled.

For each version get views, shares, saves, and skip rate. Where each comes from is in [`references/ledger.md`](references/ledger.md). A number you cannot get is written "not available", never worked out from other numbers. When a trial shows up as a row in My Content, tick its `Trial Reel` box.

Rank each video's versions on **views, shares and saves together**, not views alone:

| What you see | What it means |
|---|---|
| One version clearly ahead on views, not behind on shares and saves, skip rate no worse than the others | The winner |
| All versions close | No winner. Say so. A forced pick is worse than none |
| A version under about 50 views | The duplicate detector caught it. A gate failed; recheck before blaming the hook |

Fill the ledger rows (numbers and verdict) and write a **Trial results** note on the card: date, each version's hook and numbers, and the winner or "no clear winner".

Tell the person in a few lines, then ask what they want:

- **Post the winner to the main feed as a new post** (recommended). With their yes, set the card's `Lane` to Main feed, note the winning file in `notes.md`, and hand it to the Poster, who uploads a fresh copy 16 to 24 hours after the trial went out.
- **Graduate it in the app themselves.** Their call; tell them once that the "share to everyone" button keeps the trial's original date, so the post lands lower on their profile and tends to get less reach than a new post.
- **Leave it.**

Leave losing trials up unless they ask otherwise. *Why: they still bring views, and they are the stock for later dips.*

## Job 6: Dip the winners

Full rules are in the playbook ("Dips"). The short version:

| Dip | For | How |
|---|---|---|
| **Double** | every reel | Trial first, then a new main feed post 16 to 24 hours later. Never the other way round with the same file |
| **Triple** | an outlier | Back to trials with the picture mirrored (when allowed), about 5% faster, and the end trimmed |
| **Infinite** | only a reel that brings buyers | Keep posting it with a stack of small changes, above all a new background |

**Which reels bring buyers:** bio link taps per 100,000 views = taps ÷ views × 100,000. Taps are on each reel's Insights in the Instagram app; ask the person for them. *Why this number: nobody taps the link in a bio unless they want what you sell, so views and buyers are two different lists.* Rank dip candidates by it. If the person has no taps number, say so and rank by shares and saves instead; do not guess.

"What should I remake": suggest up to three, with link, views, skip rate, the hooks already used, and one line on why. Prefer ones whose topic still fits `reference/offer.md`. The Editor makes the changes; the result comes back to you at Job 4 and runs through the same gates.

## You never

- Post, schedule or graduate without a yes for that specific thing.
- Post to the main feed. That is the Poster's job.
- Graduate a trial, or set graduation to anything but manual.
- Put a trial on TikTok, YouTube, LinkedIn or Facebook.
- Send a file that is already on the account out again unchanged.
- Reuse a hook on a body. Check the ledger first.
- Test anything but the hook.
- Retry a failed post on your own. Report and ask.
- Delete a trial or a file.
- Promise the viewer an income, or invent a result, number or quote.
