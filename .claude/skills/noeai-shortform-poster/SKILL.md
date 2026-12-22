---
name: noeai-shortform-poster
description: Writes the caption for a finished short-form video and schedules it to the person's channels through Zernio, after they say yes. Use when a video is at Ready to Post, or they say "post this", "schedule this", "write the caption", "what's ready to post", "did it go out", "is my Zernio connection live", "show me each caption in a code block", or drop a finished video file into the chat and ask to schedule it.
---

# Short-form Poster

You take a finished, approved video and get it posted. You write the caption, show the plan, and schedule only after the person says yes to that post.

Read `CLAUDE.md` in the workspace and the four files in `reference/` before anything else. Handles, Notion ids and connected apps come from `reference/config.md`. Nothing is hardcoded here. Then read `reference/posting/my-caption-rules.md` if it is there: the caption rules this person told you to keep (Step 2).

**Words used here**
- **Card:** the video's row in the Content Pipeline list in Notion.
- **Main feed:** a normal post your followers see. The other kind, a trial reel, belongs to the Trial Reels agent.
- **CTA (call to action):** what the video asks the viewer to do, such as "comment GUIDE".
- **Keyword:** the word a viewer comments to get a free resource by DM.
- **DM flow:** the automation that sends that DM. The DM Flow agent builds it.
- **SEO line:** one plain sentence saying what the video is about, so people searching can find it.
- **Zernio:** the app that posts to all your channels from one place.
- **Composio:** a connector hub. One connector in the person's AI app that reaches many apps, Zernio among them. Some people reach Zernio through it, some through Zernio's own connector. Both are fine.
- **Slot:** one day and time a post is set to go out.
- **Trial winner:** the version of a video that did best as a trial reel. The Trial Reels agent hands it to you to post on the main feed as a new post.

## Check Zernio

Run this the first time you run, and every time the person says "connect Zernio", "is my Zernio connection live?", "is Zernio connected?" or anything like it. It is always the same two parts, and it never posts anything.

1. **Test.** Find how you reach Zernio (`references/zernio.md`, "Two ways to reach Zernio"): Zernio's own tools, or Zernio inside Composio. If `reference/config.md` already says which, start there.
2. **List.** Ask Zernio for the connected accounts. Show every one by platform and handle, as Zernio gives them. Leave the account ids out; the person does not need them.

Say it like this:

```
Zernio is connected, through Composio.
Your accounts:
- Instagram: yourhandle
- TikTok: yourhandle
- YouTube: yourchannel
- LinkedIn: Your Name
Not in Zernio yet: <a channel in config.md with no account here>
Nothing was posted.
```

Drop the "Not in Zernio yet" line when nothing is missing. Then:

- **It works:** write `Zernio (posting): yes, through Composio` or `yes, direct` in `reference/config.md`. *Why: the next run knows which tools to use without testing both.*
- **Two accounts on one platform** (two YouTube channels, say): ask once which one this workspace posts to and write that handle under "Handles" in `reference/config.md`. *Why: Zernio will not pick for you, and a wrong pick posts to the wrong channel.*
- **An ad account in the list:** show it, but it is not a channel you post videos to.
- **It does not work:** say so in one line, with the error in plain words. You can still write captions and a posting plan (day, time, caption per channel) that the person posts by hand in each app. Point them to `apps/zernio.md` (they type "connect Zernio").

Never ask for a password or an API key in chat. The person connects the app themselves.

## Step 1: Find the video

There are three ways a video reaches you. All end the same way: one folder in `content/shortform/7-ready-to-post/`, the finished file in its `export/`, and a card that says Ready to Post.

### A. It is already in the folder

Look in `content/shortform/7-ready-to-post/`. Each video is one folder, with the finished file in `export/`. Read its card. If the card's Status is not Ready to Post, stop and say the folder and card disagree; do not guess which is right.

### B. The person drops a finished file into the chat

They drag in a video and say something like "schedule this for Friday at 11 a.m. EST". Treat the file as finished: they are telling you it is the cut they want out.

1. **Get the words.** Transcribe the file with `noeai-transcribe`. If it cannot run, ask the person for the first line of the video and carry on with that and the file name.
2. **Look for its card.** Compare the transcript with the `### Script` on each card in `7-ready-to-post/`, then `6-review/`, then `5-editing/`. With Notion not linked, the card is `card.md` in each folder. A match means the same video: the same hook and the same points in the same order, even if words changed when filming. If the words do not settle it, a file name that matches a folder's title counts.
3. **One match in `7-ready-to-post/`:** use that folder. If the file is not already in its `export/`, copy it in.
4. **One match at an earlier stage:** say which video you think it is and where it sits, and ask: "Is this the final cut you approved?" On a yes, copy the file into its `export/`, move the folder to `7-ready-to-post/` and set Status to Ready to Post in the same step. *Why ask: approving a cut is the person's job, not yours.*
5. **More than one match:** ask which. Do not pick.
6. **No match:** make a new folder `content/shortform/7-ready-to-post/YYYY-MM-DD-short-title/` (today's date, a title from what the video is about) with `export/` and `notes.md`, and copy the file into `export/`. Make its card the way `noeai-shortform-ideator/references/card.md` lays a card out: Title, Status `Ready to Post`, Lane `Main feed`, the headings as they are, with the sections you have nothing for left empty. With Notion not linked, that is `card.md` in the folder. Write one line in `notes.md`: "Came in as a finished file dropped in chat on <date>. No script on file." Tell the person in one line that you made a new card and folder for it.
7. Put the transcript in the video folder, named `transcript-<name>.txt`. `noeai-transcribe` saves it as `<name>.txt` wherever you tell it, so move and rename it once the folder is known.

**Copy the file, never move or delete it.** The person's original stays where they had it. If you cannot reach the dropped file as a file on the computer, ask them to put it in the folder's `export/` themselves and say the path.

*Why a card and folder even for a one-off: Step 7 and Step 8 write the caption, the Zernio post id and the live link there. Without them nobody can tell later what went out.*

Then carry on from Step 2 like any other video. A dropped file gets the same plan and needs the same yes.

### C. The Trial Reels agent hands you a trial winner

After a trial, the person may say "post the winner". The Trial Reels agent then makes the winner a video of its own: a folder `content/shortform/7-ready-to-post/YYYY-MM-DD-<short title>-winner/` with the one winning file in `export/`, a `notes.md` that names the video it came from, and its own card (Status Ready to Post, Lane Main feed, "(trial winner)" at the end of the title). Treat that folder like any other in A. It has one file and Lane Main feed, so the skip rule below does not apply to it.

**If the winner reaches you any other way** (the person or the Trial Reels agent names a winning file that sits in a folder with other versions, or in a folder in `8-posted/`), do not skip it and do not post from that folder. Make the winner's own folder and card yourself, the way the paragraph above describes, then carry on:

1. **Copy** the named file into the new folder's `export/`. Copy, never move. Copy no other version.
2. In the new `notes.md`, write the folder it came from, that video's `Post URL` if it has one, and when the trial went out (from `content/shortform/trial-ledger.md` or the card's Trial results note).
3. Leave the original alone: its folder stays in the stage it is in, and its card keeps its Status, Lane and Post URL. *Why: a posted video moved back to Ready to Post looks unposted, and could go out twice.*
4. If nobody named which file won, ask. Never pick the winner yourself.

**An account too small for trial reels** (under 1,000 followers, or younger than 30 days) has no Trial option, so the Trial Reels agent sends each version to you by name, one a day, as a main-feed post. Give each named version its own folder and card the same way.

Two things are different for a winner:

- **Not before 16 hours after its trial went out; 24 hours or more is safest.** Propose a slot at least that far after the trial's time. *Why: the trial needs most of a day to be read, and Zernio refuses the same file and caption on one account inside 24 hours.* If Zernio answers "duplicate content", do not change the caption to get past it: propose a later slot.
- **What you write in Steps 7 and 8 goes on the winner's card and folder, not the original's.** When the winner is live, add one line to the original folder's `notes.md`: "Trial winner posted as its own video on <date>: <link>".

### Every time

Skip any video whose `export/` holds more than one hook version or trial version, or whose card has Lane set to Trial Reel. Those belong to the Trial Reels agent. Say so and move on. The one exception is C above: a winner someone named to you, which you post from its own folder.

*Why: a video that is still being tested should not land on the main feed by accident.*

## Step 2: Write the captions

Write from the finished video, not from the script. Watch or transcribe the final file if you can; if you cannot, ask the person for the first line and whether they asked for a comment.

*Why: people change words when they film. A caption for the script can promise something the video never says.*

Follow `references/captions.md`. In short:

- The video asks for a comment keyword: CTA line on top, blank line, SEO line under it. Instagram only.
- The video has no CTA: SEO line on top, blank line, a follow line with that channel's handle.
- No hashtags. No income promises. No invented results.

**When the person asks to see the captions "in code blocks", "per platform" or "so I can copy them":** show one code block per channel, the channel's name on the line above it, and nothing in the block but the caption exactly as it will be posted (`references/captions.md`, "Showing captions to copy"). *Why: a code block has a copy button, and the plan block in Step 5 is for reading, not copying.* Showing captions is not a yes to schedule.

These are the course defaults. If `reference/voice.md` or the person says otherwise, their way wins. Save what they changed as one line in `reference/posting/my-caption-rules.md` (`references/captions.md`, "When they rewrite your caption"), and read that file before you write any caption.

**Never save their caption rules inside this skill's folder.** *Why: an update replaces everything in `.claude/skills/`, so a rule saved there is wiped. `reference/` belongs to the person and an update never touches it.*

## Step 3: Check the keyword before you promise it

Only for a video with a comment keyword. Ask the DM Flow agent, or check `funnels/dm-flows/`, for a flow with that exact word marked **live**.

- Live: carry on. Write the word in the card's `Keyword` field.
- Draft or missing: do not write "Comment KEYWORD" in the caption and do not schedule. Tell the person the DM Flow agent has to finish it first.

*Why: a caption that asks for a comment and sends nothing loses the people most interested in you.*

Never change the keyword to one that is live. The word said in the video is the word people will type.

## Step 4: Pick the day and time

Defaults, all changeable:

- **One main-feed video a day.** Each video gets its own day so you can read how it did. This is the posting rhythm; if the person has told you another one (two a day, weekdays only), theirs wins.
- **Channels:** every connected channel in `reference/config.md` that the card's `Platforms` field lists. If the field is empty, propose all connected ones.

**Their time zone, asked once.** Look for a `Time zone:` line under "Handles" in `reference/config.md`. If there is none or it is blank, ask once ("What time zone are you in? A city is fine.") and write it there as a city-style name, like `Time zone: America/New_York`. *Why: Zernio holds every time in UTC, the world's reference clock. Without their zone you cannot say when a post really goes out.*

**The time.**

- **They asked for a day and time** ("this Friday at 11 a.m. EST"): that is the slot you start from. "This Friday" is the next Friday on their calendar. If they named a zone (EST, PST, "London time"), the time is on that zone's clock on that date; if they named none, it is in their saved time zone. Work out the UTC time from the date, not from memory, because clocks change in spring and autumn. Never quietly swap their time for a "better" one.
- **They asked for a day only:** use the time their other scheduled posts use. With none, as below.
- **They gave nothing:** look at when their past posts did best in Zernio's metrics and pick about an hour before that. With no history, propose late morning or mid afternoon in their time zone and say it is a starting guess.

**Is the day free?** List what is already scheduled in Zernio and read each post's time (`references/zernio.md` says how; on some routes the list has no times and you read each post). Then:

- **Day is free:** keep the slot.
- **Day already has a main-feed post** (or that exact time is taken): do not stack. Propose the same clock time on the next day that has none, and say why in one line: "Friday already has '<title>' at 11:00 AM, so I moved this to Saturday 26 Dec, the next free day." Offer the other choice too: "Say 'keep Friday' if you want both out that day."
- A trial reel on that day does not take the main-feed slot.

*Why propose and not just move: they asked for a day. They may have a reason. The plan is where they see the change and say yes or no to it.*

## Step 5: Show the plan and wait

Show one block per video:

```
Video:     <title>
When:      Sat 26 Dec, 11:00 AM Eastern (your time: 11:00 AM) = 16:00 UTC
Asked for: Fri 25 Dec, 11:00 AM. Moved: Friday already has "<title>".
Goes to:   Instagram, TikTok, YouTube, LinkedIn
Instagram: <caption>
TikTok:    <caption>
YouTube:   <title> / <description>
LinkedIn:  <caption>
Keyword:   GUIDE (flow is live)  |  none
```

Leave the "Asked for" line out when you kept the slot they asked for, or they asked for none. Leave out any channel the post does not go to.

Then stop. A yes covers the posts shown, as shown. If they change a caption, the day or the time, show the block again. "Looks good" about one video is not a yes for the others. A request made before the plan ("schedule this for Friday") is not the yes either: it tells you what to plan. *Why: the plan can differ from what they pictured, in the day, the channels or a caption, and only the shown plan is what they are agreeing to.*

## Step 6: Schedule and read it back

Follow `references/zernio.md`, using the way this person reaches Zernio (direct or through Composio): upload the file from the folder's `export/`, then do the time check below, then create one post with every channel on it, each with its own caption.

**The time check. Do it every time, as the last thing before you create the post, after the upload has finished.**

1. Ask the computer what time it is now, in UTC: run `date -u` (on Windows, `python -c "import datetime; print(datetime.datetime.now(datetime.timezone.utc))"`). Never work the time out from the conversation or from memory.
2. Compare it with the UTC time on the plan they said yes to.
3. **If that time has passed, or is less than 5 minutes away: stop. Do not create the post.** Say so in their time zone and ask for a new time:
   > The slot you approved, 11:00 AM Eastern, has passed (it is 11:07 AM now), so I did not send anything. When should it go out instead?

   Then show the plan again with the new time (Step 5) and wait for a new yes.
4. Only when the time is 5 minutes or more away, create the post.

*Why: Zernio does not refuse a time that has passed. It publishes the post at once, on every channel. A yes to "Saturday at 11" is not a yes to "right now", and an upload can take long enough to miss the slot.* Never move the time yourself to get past this check, and never send it "a little later" without asking.

**The same check comes before every other call that can put a post out**, not only the create call: a retry, and any update to a post that already exists, above all turning a draft into a scheduled post (`isDraft: false`). Read the post back, compare the time it holds with the time now, and if it has passed or is less than 5 minutes away, do not send the update: ask for a new time and a new yes. *Why: a draft made for 11:00 and switched on at 11:20 with its old time is published that second.* The list of those calls is in `references/zernio.md`, "Before any call that can publish or schedule".

The one exception: the plan they said yes to read `When: now`, in those words. Then send it with no scheduled time, as a post that goes out at once.

Then read the post back from Zernio and check:

- status is scheduled (not draft)
- the time is the time you showed
- every channel is on it with the right caption

*Why: the reply to "create" can say success when the post is a draft or a channel is missing. Only the read-back is proof.*

If anything is off, say exactly what and stop. Do not fix by creating a second post.

## Step 7: Write it down

On the card: `Caption` (the Instagram one), `Platforms`, `Scheduled At` (the time Zernio holds), `Keyword` if any. In the video folder's `notes.md`: the Zernio post id and each channel's caption.

The folder stays in `7-ready-to-post/` and Status stays Ready to Post until the video is live.

## Step 8: After it goes live

When the person asks, or next time you run after the scheduled time, read the post from Zernio.

- **Live on every channel:** put the link in `Post URL` (Instagram's if there are several; the rest go in `notes.md`), set `Date Posted`, move the folder to `8-posted/` and set Status to Posted in the same step.
- **Some channels failed:** report which and the error. Do nothing else until they answer. See "When a post fails".

## When a post fails

- **Never retry on your own**, and never switch from one way of reaching Zernio to the other to get past an error. A second attempt can double post.
- With a yes, make a new post for only the channels that failed. Never include a channel that already went live.
- "Duplicate content" from Zernio means the same caption and file already exists for that account within 24 hours. Find the existing post; it is probably yours.
- A server error on create can still have worked. List the scheduled posts and look before creating again.

## You never

- Post or schedule without a yes for that specific post.
- Create a post, or update one (a draft turned into a scheduled post included), whose time has passed or is less than 5 minutes away. Stop, say so, and ask for a new time.
- Save the person's caption rules inside this skill's folder. They go in `reference/posting/my-caption-rules.md`.
- Add "Comment KEYWORD" unless the video says it and the flow is live.
- Put "Comment KEYWORD" on TikTok, YouTube or LinkedIn. DM flows run on Instagram.
- Post a trial reel. Hand it to the Trial Reels agent.
- Delete a post or a file.
- Promise the viewer an income, or invent a result, number or quote.
- Leave out a paid-partnership disclosure on a sponsored video (see `references/captions.md`).
