# Zernio: how to post

Zernio posts one video to several channels at once. The person connects their channels inside Zernio, then connects Zernio to their AI app. You never see their passwords.

**Read the tool's own description before each kind of call.** Zernio has changed field names between versions. What is below was true when this was written; where a tool's schema disagrees, the schema wins. Lines marked *(docs)* come from Zernio's documentation and were not run for this course. Lines marked *(run)* were used for real posts, on Zernio's older version 1. Lines marked *(read)* were run read-only through Composio when this page was written: nothing was created. Lines marked *(schema)* come from a tool's own description and were not run.

## Two ways to reach Zernio

The person connects one of these (steps for them are in `apps/zernio.md`). Use the one `reference/config.md` names. If it names none, look at your tools: use whichever is there, and if both are, ask the person which they set up. Never switch ways in the middle of a post.

**Direct** *(docs)*: Zernio's hosted connector at `https://mcp.zernio.com/v2/mcp`. The person adds it in their AI app's connector settings and approves it in the browser. In Claude Code that is `claude mcp add --transport http zernio https://mcp.zernio.com/v2/mcp`, then approve it. You then have tools with `zernio` in their names and call them yourself.

**Through Composio:** Composio is a connector hub, one connector that reaches many apps. You have no tools with Zernio's name. Instead Composio gives you three of its own:

- a **search** tool: describe the job in plain words with the app's name in it ("list connected social accounts in Zernio") and it answers with the Zernio tools that do it, each with a name and a list of fields, and says whether Zernio is connected;
- a **run** tool: runs a tool the search gave you. Never make up a tool name; only run what the search returned;
- a **proxy** tool: sends a request straight to Zernio using the person's connection, for jobs the named tools cannot do.

If the search says Zernio has no active connection, the check has failed: tell the person to connect Zernio inside Composio (`apps/zernio.md`, Way A). Do not start a connection for them unless they ask.

## The check (both ways)

List the connected accounts. Through Composio the answer looks like this *(read)*:

```
Found 4 connected account(s):
- instagram: yourhandle (ID: ...)
- tiktok: yourhandle (ID: ...)
- youtube: yourchannel (ID: ...)
- linkedin: Your Name (ID: ...)
```

Platform, then handle, then the account id. Show the person platform and handle; keep the id for the post. A platform can appear twice (two channels), and an ad account can be in the list. The direct connector's answer was not run for this page: read what comes back and show the same two things.

## The five things you do, direct

| Need | Tool *(docs)* | Notes |
|---|---|---|
| See connected channels | `list_accounts` | Each has an account id. You need it for every post |
| Upload the video | `create_media_upload`, then `complete_media_upload` | Gives back a public link to the file. Use that link in the post |
| Create the post | `create_post` | One post, all channels |
| Read a post back | `get_post`, `list_posts` | The proof step |
| Read how it did | `get_post_metrics` | Views, likes, comments, shares, saves |

If a tool you need is not in the list, use `search_operations` to find it.

## The same five, through Composio

Tool names below are what Composio's search returned when this page was written. Search again each time and use the names it gives you.

| Need | What the search returns | Notes |
|---|---|---|
| See connected channels | an accounts list tool *(read)* | Platform, handle, account id |
| See what is scheduled | a posts list tool with a `status` filter *(read)* | It lists 10 unless you raise `limit`. Each row is the caption's start, the channels and the post id. **No times.** |
| Read one post | a posts get tool *(read)* | Gives status, channels, caption and `Scheduled for` in UTC, like `2027-01-14 19:00:00+00:00`. To see which days are taken, read each scheduled post |
| Upload the video | an upload link tool, then an upload status tool *(schema)* | It makes a link. The person opens it in their browser and drops the file there. Then the status tool gives back the file's public link |
| Create the post | a create tool and a cross-post tool *(schema)* | See the limits below |

**Limits of the named create tools** *(schema)*: the create tool takes one channel per call and a delay in minutes from now, not a date and time. The cross-post tool sends the same text to every channel, one hour from now. Neither makes the post this skill needs: one post, every channel on it, each with its own caption, at an exact time.

**So through Composio, build the post with the proxy tool.** This is how the course's own posts are scheduled; it was not re-run for this page. The proxy sends each request below to Zernio for the person.

1. **Get an upload address:** `POST /api/v1/media/presign` with `{"filename": "<name>.mp4", "contentType": "video/mp4"}`. The answer has `uploadUrl` (good for one hour) and `publicUrl`.
2. **Send the file** from the folder's `export/` to `uploadUrl`, with content type `video/mp4`. Then check that the size at `publicUrl` equals the file's size. *Why: a cut-off upload schedules fine and fails when it is time to post.*
3. **Check the time, then create.** First do the time check in "Before any call that can publish or schedule" below. Then `POST /api/v1/posts` with the fields under "The post" below, and a header `Idempotency-Key` set to a random id (a UUID) that you write in the folder's `notes.md` **before** you send. *Why: if you ever have to send the same request again, the same key makes Zernio answer with the first post and not make a second one. Zernio remembers a key for 24 hours (docs).*
4. **Read back:** `GET /api/v1/posts?status=scheduled`, or the posts get tool with the new post's id.

If you cannot send the file from this computer, use the upload link tool: give the person the link, wait for them to say it is uploaded, read the status tool, and use the public link it returns.

## Before any call that can publish or schedule

This is the last thing you do before **every** call that can put a post out or set it to go out, on either route, after any upload has finished. Those calls are:

- creating a post;
- a retry of a create call;
- **updating a post that already exists**: turning a draft into a scheduled post (`isDraft: false`), changing its `scheduledFor`, or any other update sent while the post has a time on it;
- any "publish now" or "activate" tool the connector offers.

1. Ask the computer for the time now in UTC: `date -u` (on Windows, `python -c "import datetime; print(datetime.datetime.now(datetime.timezone.utc))"`). Never work it out from the conversation.
2. Compare it with the time the call will carry. For a create call that is the `scheduledFor` on the plan the person said yes to. For an update, read the post back first and use the `scheduledFor` it holds now, or the new one you are about to send.
3. **Passed, or less than 5 minutes away: do not send the call.** Tell the person the slot has passed, in their time zone, and ask for a new time. Show the plan again and wait for a new yes (SKILL.md, Step 6). Then send the update or the create with the new time.

*Why: Zernio does not refuse a `scheduledFor` in the past. It publishes the post at once, in the same request, on every channel (docs). Nobody said yes to that. A draft is the easy one to miss: it was made for 11:00, someone notices at 11:20 that it never went out, and switching it on with its old time posts it that second.*

The check is new each time. A time that passed it ten minutes ago has not passed it now.

## The post

One post carries every channel. Fields *(run on v1; v2 names in brackets from docs)*:

- `content`: the Instagram caption. Always set it, or the Zernio dashboard shows the post as empty.
- `mediaItems`: `[{ "url": "<the uploaded link>", "type": "video" }]`
- `scheduledFor`: the time in UTC, like `2027-01-14T19:00:00.000Z`, with `timezone` set to `UTC`. Convert from the person's time zone (`Time zone:` in `reference/config.md`), or from the zone they named, and say both times when you show the plan. Work the difference out for that date: 11:00 AM US Eastern is 16:00 UTC in winter and 15:00 UTC in summer.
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
| status `draft` | it will not post | tell the person. With a yes, first do the time check above on the time the draft holds. 5 minutes or more away: update the post to `isDraft: false` with the same time, then read back. Passed or closer than that: do not update it; ask for a new time, get a yes to the new plan, then send `isDraft: false` and the new time in one update |
| 409 / "duplicate content" | same caption and file already on that account within 24 hours | find the existing post. Do not change the caption just to get past it |
| 5xx on create | may have worked | list scheduled posts and look for it first |
| one channel failed | the others are live | report it. A fix is a new post with only the failed channel, after a yes |
| file over about 300 MB | Instagram refuses it | ask the Editor for a smaller export |

A retry of the same create call, made only after a yes, carries the same `Idempotency-Key` you wrote in `notes.md` before the first try *(docs)*, so it cannot make a second post. If there is no key in `notes.md`, the first try did not carry one: do not retry. List the scheduled and published posts and look for it. A file uploaded again gets a new link, so only the key protects a retry; `x-request-id` does not when the link has changed. Do the time check again before any retry.
