# The trial reels playbook

Last updated: 2026-12-21

The rules behind the skill, and the reason for each. The hook-testing framework is Devin Jatho's, Nexus Creator ("Trial Reels System"). The steps the agent follows are in `SKILL.md`; this file is the why and the detail.

Instagram changes how trial reels work without notice. A newer playbook arrives with an update to this system: the person types **check for updates**. When the date above is more than 30 days old, the agent says so in one line at the start of a run. It does not search the web each time it runs.

## A new version of a winner

The first thing to do with trial reels, because it needs no filming: take a video that already worked and run a copy that looks different.

**How to tell a video worked.** Two of the person's own numbers, read together:

- **Skip rate**, the share of viewers who swiped away in the first seconds. Under 50% means the hook held. 50% or more means the opening lost people, and the video needs a new hook, not a new look.
- **Outlier score**, the video's views against their usual. 2.0 or more is a winner here.

Both are readings of the person's own videos. They say nothing about how the same video would do on another account.

**Why it needs the raw or the Edits project.** A video downloaded from Instagram has the text hook and the captions burned into the picture. Nothing on it can be moved, reworded or recoloured. The raw recording, or the project in Edits where the text and music are still separate pieces, is what makes a different-looking copy possible. So: keep every raw in its video's folder, and never delete an Edits project of a video that did well.

**The changes people use**, alone or together:

| Change | Detail |
|---|---|
| Text hook | New words, a new colour pair, a new font |
| Other words on screen | Another colour, for example the numbers in a list |
| Mirror | The picture flipped left to right, on the camera only so the words stay readable |
| Zoom | In by 0.05, or out by 0.05 when the picture was already zoomed in |
| Speed | 0.05 faster or slower |
| Music | A different song from Instagram's library inside Edits |
| Filter | A light one over the picture |

One video can become many versions, because each combination is a different-looking video. Each version carries new text hook words and at least two other changes, and differs from every other version of the same video.

**What is not known.** Instagram does not publish how its duplicate check works. These are the changes people use, and the gates in `checks.md` come from one account's batches. Nobody can promise a set of changes gets through. The read the next day is the test: a version under about 50 views was probably read as a repeat, and the ledger shows which changes it had.

## Why hooks and nothing else

On most accounts the middle skip rate sits near 60%: more than half the people who see a reel leave in the first three seconds. The reels that take off are almost always the ones under 50%. So a reel with a high skip rate and good views is a good video behind a weak opening. Fixing the opening costs a few minutes of filming. Until the skip rate moves, nothing else is worth testing.

## The three kinds of reel

| Kind | Hook (skip rate) | Views against baseline | Shape of the retention graph | Fix |
|---|---|---|---|---|
| **Buried** | weak (50% or more) | at or above | A sharp drop in the first 3 seconds, then steady | New hook, same body |
| **Leaky** | good (under 50%) | at or below | Holds the opening, then slides down | Cut the weak part or reorder |
| **Outlier** | good | 2 times or more | Flat | Dip it |

The **retention graph** is the line in a reel's Insights showing how many people were still watching at each second.

**Baseline** = the middle value of views across the person's teaching, talking reels from the last 90 days. Trial reels, clips under 12 seconds, scenery clips and memes are left out.

## Hook directions

A direction is the angle a hook comes from. Three hooks in three directions test three ideas. Three rewordings of one line test nothing.

| Direction | What it does | Example, for a video about a new Instagram setting |
|---|---|---|
| Shock | States the surprising fact flat out | "Instagram just changed who sees your reels." |
| Quiet change | Says something was slipped in without notice | "Instagram added this without telling anyone." |
| Gift | Frames it as something handed to the viewer | "You were just given a free way to get clients." |
| Deadpan | Calm and serious, no hype | "If you want more followers, this one matters." |
| Provocation | Challenges what the viewer is doing now | "You are posting reels the wrong way." |
| Their question | Opens with the question they already ask | "Why do my reels stop at 200 views?" |
| A number | Leads with a real figure from the body | "Three settings, two minutes." |

Rules for every hook:

- Sayable in under four seconds.
- It promises only what the body delivers. A hook the body does not pay off raises the skip rate of the next video too.
- It sounds like `reference/voice.md`.
- A number in a hook is a real one from the body or the person. Never an income promise.
- It has not been used on this body before. The ledger says what has.

**Text hook:** two to five words on screen that sum up the spoken hook. Spoken: "You were just given a free way to get clients." Text: "FREE CLIENT PAGE".

A hook has three layers: what is said, what is written, and what the first second looks like. Change the said and written ones on every version. A new first shot is a bonus.

## Leaky reels

The Editor's work, not a hook test. Ask the person for a screenshot of the retention graph, find where the line drops, then one of two fixes:

- **Cut the dip.** Remove the weak tip in the middle, the slow stretch right after the hook, or the ending where people leave.
- **Reorder.** Best tip first, weakest in the middle, second best last. Or move the ask for a comment or follow to the middle when the end is where people leave.

The fixed cut is a new version and runs through the gates like any other. Fix a leaky reel only when the topic matters to the offer. Otherwise the next video is a better use of the hour.

## Rules for testing

- Only hooks. Not the ending, not the order of tips, not the length.
- Directions, not rewordings.
- At least three spoken hooks per body.
- All versions of a video go out on the same day, are read 24 hours later, and the winner goes to the main feed as a new post. Losers stay up.
- 5 to 10 trials a day is normal. Instagram does not publish its limit, and an account that goes over it can lose trials for 30 days. So 10 is a ceiling.

## What the duplicate detector does

Instagram compares the whole video, not just the opening, with everything the account has posted, the main feed included. What follows from that:

- A file already on the feed, sent out again as a trial unchanged, gets a tiny fraction of its first run.
- A version that repeats an earlier version's text hook and has no other change gets close to nothing.
- A version with a new text hook and two more changes was treated as new in the batches this comes from. That is one account's experience, not a rule Instagram has published.
- Getting caught costs that one post its reach. Nothing else happens to the account.

This is why every version passes the gates in `checks.md` before it goes out.

## Dips

| Dip | For | How |
|---|---|---|
| **Double** | Every reel | Trial first. 16 to 24 hours later, a new main feed post from a fresh upload, through the Poster. Never the feed first and then a trial of the same file: that is exactly what the detector catches |
| **Triple** | A winner (2 times baseline or more) | Back to trials as a new version: new text hook words and at least two more changes, for example the picture mirrored, 0.05 faster, and the end trimmed |
| **Infinite** | Only a reel that brings buyers | Post it again and again with a stack of small changes each time: zoom in up to 25%, light and dark swapped, up to 10% faster, a new text hook, new text colours, and above all a new background. A new background needs a green screen recording |

**Mirroring rules** (the Editor does the edit):

- Mirror the camera layer inside the editing project, never the finished file. *Why: mirroring a finished file flips the captions and any words on screen.*
- Mirroring works once per body. The second time it is the same picture again.
- Screen recordings: do not mirror. Swap light mode and dark mode instead.
- Reaction or stitch reels where the other person's clip has words burned into it: never mirror. Use a new text hook, a speed change, a trim, the picture scaled to about 104%, and your own small picture moved to another corner.

Keep the raw and the editing project of every reel. A new version can only be made from one of them. Tell the person this when a batch goes out.

Going from trial to feed, use a new post, not Instagram's "share to everyone" button. *Why: the button keeps the trial's original date, so the post lands lower on the profile and tends to get less reach.* If the person prefers the button, that is their call; the agent never presses it.

## Which reels bring buyers

Bio link taps per 100,000 views = taps ÷ views × 100,000. Taps are on each reel's Insights in the Instagram app, under profile activity.

Views and buyers are two different lists. A reel that answers a question about price or about how the offer works often leads on taps while a story reel leads on new followers. Rank dips by taps, and keep infinite dips for the reels at the top of that list.

A taps figure on a reel with very few views is noise. Compare reels at or above baseline.

## Small accounts

Under 1,000 followers, or an account younger than 30 days, there is no Trial option. The sort and the hook writing are the same. The versions go to the main feed through the Poster, one per day, and the read compares them the same way. Views there include followers, so a difference between versions has to be bigger before it counts as a win.

## Not included

The paid workshop's recording and its bonus material are not part of this skill. The public worksheet is linked from `SKILL.md`.
