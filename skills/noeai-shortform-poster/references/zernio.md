# Zernio: how to post

Zernio posts one video to several channels at once. The person connects their channels inside Zernio, then connects Zernio to their AI app. You never see their passwords.

**Read the tool's own description before each kind of call.** Zernio has changed field names between versions. What is below was true when this was written; where a tool's schema disagrees, the schema wins. Lines marked *(docs)* come from Zernio's documentation and were not run for this course. Lines marked *(run)* were used for real posts, on Zernio's older version 1.

## Connecting *(docs)*

Zernio has a hosted connector at `https://mcp.zernio.com/v2/mcp`. The person adds it in their AI app's connector settings and approves it in the browser. In Claude Code that is `claude mcp add --transport http zernio https://mcp.zernio.com/v2/mcp`, then approve it. Exact clicks are in the lesson.

## The five things you do

| Need | Tool *(docs)* | Notes |
|---|---|---|
| See connected channels | `list_accounts` | Each has an account id. You need it for every post |
| Upload the video | `create_media_upload`, then `complete_media_upload` | Gives back a public link to the file. Use that link in the post |
| Create the post | `create_post` | One post, all channels |
| Read a post back | `get_post`, `list_posts` | The proof step |
| Read how it did | `get_post_metrics` | Views, likes, comments, shares, saves |

If a tool you need is not in the list, use `search_operations` to find it.

## The post

One post carries every channel. Fields *(run on v1; v2 names in brackets from docs)*:

- `content`: the Instagram caption. Always set it, or the Zernio dashboard shows the post as empty.
- `mediaItems`: `[{ "url": "<the uploaded link>", "type": "video" }]`
- `scheduledFor`: the time in UTC, like `2027-01-14T19:00:00.000Z`, with `timezone` set to `UTC`. Convert from the person's time zone and say both times when you show the plan.
- `isDraft`: `false`. *Why: a scheduled time plus draft makes a post that never goes out.*
- `platforms`: one entry per channel with `platform`, `accountId`, and `customContent` (that channel's caption). Channel options go in `platformSpecificData` on v1 [`platformOptions` on v2]:
  - Instagram: `shareToFeed: true` for a main-feed reel.
  - YouTube: `title`, `visibility: "public"`, `madeForKids: false`.
  - TikTok: `tiktokSettings` with `privacy_level: "PUBLIC_TO_EVERYONE"`, `allow_comment`, `allow_duet`, `allow_stitch`, `content_preview_confirmed`, `express_consent_given` all true.
  - LinkedIn: caption only.

Do not send trial reel settings from this skill.

## Reading it back

Check `status` is `scheduled`, `scheduledFor` is right, and every channel is present with its caption. Before the scheduled time each channel shows as pending; that is normal. Zernio posts a few minutes after the set time, so read results five minutes later or more.

## Things that go wrong

| What you see | What it means | What to do |
|---|---|---|
| status `draft` | it will not post | tell the person; with a yes, update the post to `isDraft: false` with the same time, then read back |
| 409 / "duplicate content" | same caption and file already on that account within 24 hours | find the existing post. Do not change the caption just to get past it |
| 5xx on create | may have worked | list scheduled posts and look for it first |
| one channel failed | the others are live | report it. A fix is a new post with only the failed channel, after a yes |
| file over about 300 MB | Instagram refuses it | ask the Editor for a smaller export |

A retry of the same create call should carry the same `Idempotency-Key` *(docs)* so it cannot make a second post.
