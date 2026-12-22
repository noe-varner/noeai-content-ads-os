# The ledger, and where each number comes from

## The ledger file

`content/shortform/trial-ledger.md` in the workspace. Create it the first time it is needed. It is the memory of the whole system: what was tried on which body, and what happened. *Why a file: the Notion lists keep one row per video, not one row per version, and a hook must never be used twice on the same body.*

Never delete a row. Add to the bottom. An empty number is written "not available".

The file has two parts.

### Part 1: Versions

One row per version sent out, trial or dip.

| Date | Body | Version file | Kind | Spoken hook | Text hook | Changes made | Gates | Link | Views 24h | Skip rate | Shares | Saves | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

- **Body:** the video folder's name, or the link of the original post for an old reel. Every version of one body carries the same value here; that is how they are found again.
- **Kind:** new version (a different-looking copy of a winner), new hook, double dip, triple dip or infinite dip.
- **Changes made:** what gate 2 was passed with, for example "text hook white on accent, mirrored, zoom in 0.05, new song". Write every change, so the read the next day shows which changes were on a version that did well and on one that got no views. Write "mirrored" when it was.
- **Gates:** "all passed", or "posted on your call, failed <gate>".
- **Link:** the trial's link, and the Zernio post id if there is one.
- **Verdict:** winner, no clear winner, lost, or caught (under about 50 views).

When the original post of a body is known, add it as the first row for that body with Kind "original", so its hook counts as used.

### Part 2: Account sort

Replaced each time the list is built. Holds the date, the window (the last 90 days), the baseline, how many reels it came from, the median skip rate, and the groups (run again, worth a new hook, leaky) with views, skip rate, length and link for each reel. Numbers the person typed in by hand are kept here so they do not have to type them again. Add a column for bio link taps when they give them.

## In Notion

- **Content Pipeline card** of the video: for a video waiting in `7-ready-to-post/` that goes out as a trial first, `Lane` (Trial Reel) and `Scheduled At`; for every video, a **Trial results** note in the card body after each read. The card of a video that is already posted keeps its Status, Lane and Post URL. A winner that goes to the main feed gets a folder and a card of its own (`SKILL.md`, job 5), and one line is added to the original's Trial results note saying so.
- **My Content list:** tick `Trial Reel` on a row that is a trial. Write nothing else there; the Researcher and the data routine own the other fields.
- If `reference/config.md` says Notion is not linked, the ledger file alone is enough.

## Where each number comes from

| Number | From Zernio | From Notion | By hand |
|---|---|---|---|
| Views | Yes | My Content `Views` (a few hours behind) | Instagram app, the reel's Insights |
| Skip rate | Usually; see `zernio-trials.md` | My Content `Skip Rate %`, when the data routine or the analysis has filled it | The reel's Insights in the Instagram app, or the Edits app, which lists it per reel |
| Shares, saves | Yes | My Content `Shares` and `Saves`, when the data routine has filled them | The reel's Insights |
| Length | From the file | My Content `Duration (s)`, when filled | The file or the app |
| Bio link taps | No | No | The reel's Insights, under profile activity |
| Hooks already used | No | My Content `Spoken Hook` and `Text Hook`, when filled | The person, or the frame 1.5 seconds in |

A screenshot of the Insights screen is fine: read the numbers off it and say back what you read so the person can catch a misread.

When a number is not available from any of these, say so plainly and name what cannot be done without it:

- No skip rate: the reel cannot be put in the "worth a new hook" or "leaky" group. It is still listed under "Run again" when it did 2 times the usual views or more, with "skip rate not available" beside it (`SKILL.md`, "How the list is built"). A read of trial results then ranks on views, shares and saves only.
- No taps: dips are ranked by shares and saves, and no reel is called a buyer-bringer.
- Never fill a gap with an estimate or with a number worked out from other numbers.
