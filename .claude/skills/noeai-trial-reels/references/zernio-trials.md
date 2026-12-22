# Zernio for trial reels

Connecting Zernio, uploading a video and the general post fields are in the `noeai-shortform-poster` skill, `references/zernio.md`. This file is only what is different for a trial.

**Read the tool's own description before each kind of call.** Lines marked *(docs)* come from Zernio's documentation and were not run for this course. Lines marked *(run)* were used for real trial reels on Zernio's older version 1.

## The post

One post per version, with one channel on it: Instagram.

- `platforms`: one entry, `platform: "instagram"`, the Instagram `accountId`, and `customContent` (the caption).
- In that entry's options (`platformSpecificData` on v1 *(run)*, `platformOptions` on v2 *(docs)*):
  - `trialParams: { "graduationStrategy": "MANUAL" }`. This is what makes it a trial. The only other value is `SS_PERFORMANCE`, which lets Instagram graduate it on its own. Never send that.
  - On v1, `contentType: "reels"` was sent next to it on every trial that worked *(run)*. Zernio's docs list only `"story"` for that field. If the tool rejects `"reels"`, leave the field out and check the read-back.
  - Do not send `shareToFeed`.
- `content` (same caption), `mediaItems`, `scheduledFor` in UTC with `timezone: "UTC"`, `isDraft: false`, as for any post.
- Upload each version as its own file. Do not reuse one uploaded link for two posts.
- Never add a Facebook entry to `platforms` on a trial, or any channel other than Instagram.
- **Check the time before every post in the batch.** Right before each create call, ask the computer for the time now in UTC (`date -u`) and compare it with that version's slot on the plan the person said yes to. If the slot has passed or is less than 5 minutes away, do not create that post or any later one in the batch: stop, say which slots were missed, and ask for new times. Show the new plan and wait for a new yes. *Why: Zernio does not refuse a time that has passed. It publishes the post at once (docs), and a batch takes a while to upload, so the first slots are the ones most easily missed. Sliding the times yourself would also break the gaps the person agreed to.* The full check is in the Poster's `references/zernio.md`, "Before any call that can publish or schedule".
- **The same check before any update to a trial that already exists.** Turning a draft into a scheduled post (`isDraft: false`), or changing its time, can publish it just as a create call can. Read the post back, compare the time it holds with the time now, and if it has passed or is less than 5 minutes away, do not send the update.
- Send each create call with its own `Idempotency-Key` header (a random id, written in the ledger row or the folder's `notes.md` before you send), as the Poster's `references/zernio.md` says. One key per version, never shared.
- Before creating a day's posts, list what is already scheduled or published for that day and count it toward the ceiling of 10. Ask the person about trials they posted in the app; Zernio cannot see those.

## Reading it back

`get_post` *(docs)* for each one. Require all three:

1. `status` is `scheduled`
2. the time is the slot you planned
3. the Instagram entry shows `trialParams.graduationStrategy` as `MANUAL`

Check the third on what Zernio returns, not on what you sent.

## Getting the numbers

| Number | From Zernio | By hand |
|---|---|---|
| Views, likes, comments, shares, saves | `get_post_metrics` *(docs)* | Instagram app: open the reel, View insights |
| Skip rate | On v1 the analytics call returned a `reelsSkipRate` field for reels *(run)*. Zernio's current docs do not list it, so it may be missing | Instagram app insights for the reel, or Meta's Edits app, which lists it per reel |

| Bio link taps | Not available | Instagram app, the reel's Insights, under profile activity |

If skip rate is not returned, ask the person to read it from the app for each version. Never work it out from other numbers.

## Numbers for the whole account (sorting, and the daily look)

The analytics call lists the account's posts with their numbers, including views and, when Zernio returns it, `reelsSkipRate` per reel. Read the tool's description for how to ask for a date range and for the next page; ask for the last 90 days.

- Check the first few rows against what the person sees in the app before trusting the list.
- If the list only holds posts made through Zernio, or has no skip rate, say so. Use the My Content list in Notion for views and links, and ask the person for skip rates from the Instagram app or the Edits app. A screenshot is fine.
- Trial reels may appear in the same list. Leave them out of the baseline.

## Things that go wrong

| What you see | What to do |
|---|---|
| 409 / "duplicate content" | Two versions have the same caption and file, or the post already exists. Find the existing post. Fix the caption's first line only if they really are two versions |
| status `draft` | Report it. With a yes, check the time first (`date -u` against the time the draft holds). 5 minutes or more away: update to `isDraft: false` with the same time and read back. Passed or closer: do not update it; Zernio would publish it at once. Ask for a new time, get a yes, then send `isDraft: false` and the new time in one update, and read back that graduation is still `MANUAL` |
| Graduation is not `MANUAL` on the read-back | Stop the batch and report. Do not let it go out |
| The trial published as a normal reel | Report at once with the link. The person decides whether to archive it in the app |
| 5xx on create | It may have worked. List scheduled posts before creating again |
| A slot on the approved plan has passed before its post was created | Do not create it; Zernio would publish it at once. Stop the batch, report, and ask for new times |
| Instagram refuses a trial, or says trials are not available | The account may be over its daily limit or not eligible. Stop the batch, report, and do not retry that day |
