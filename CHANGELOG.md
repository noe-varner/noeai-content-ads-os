# Changelog

## 0.18.0 (2026-12-21)

- New: video ads. Tell your Ad Creator "turn this video into an ad" with a file, or name a video from your Content Pipeline. It uses the version with no music, because music from Instagram's library cannot be used in a paid ad. It writes the ad words in your voice, runs the rules check on what is said, what is on screen and the ad words, saves a cover picture and makes one Ad Pipeline card. Say "approved" to mark it ready. It needs no KIE.
- If the video itself promises a result, it stops and tells you what to cut and where.
- New: a second way to connect your ad account. "connect Meta Ads" now works with Meta's own connector or with Zernio. Through Zernio your agents can read your results and pause one ad. Ads are built and switched on only through Meta's own connector, always switched off first, because an ad made through Zernio starts switched on.
- "make 3 ads like the one I picked" now works in a new chat: your Ad Researcher saves your pick and your Ad Creator reads it.
- "how do I set up tracking" now has steps in your Ad Launcher.
- Your Ad Launcher never builds the same ad twice, and asks for a fresh yes before every build.

## 0.17.1 (2026-12-21)

More safety fixes from a second code review.

- Do once: replace the text of both daily routines again (ask your Content Analyst for it).
- Your daily Apify number now covers the two daily routines only, half each, and only reels from the last 30 days. Anything you ask for in a chat shows its cost and waits for your yes.
- Turning automatic breakdowns off, or changing your daily number, now changes the routines themselves. Before, they could keep spending.
- Review pages: your agent asks before it first puts your clips or video on a page online. Recordings with other people in them stay on a page on your computer unless you say otherwise.
- A clip that is recut after your note is checked again for people who have not agreed to be shown.
- A decision you change on the clips review page can no longer be lost while the page is loading.
- Clips sent to the Editor are now edited from the rough cut itself. Before, the Editor could fail on them.
- Posting: the time is also checked before a draft is scheduled, not only before a new post.
- Updates: `apply` now takes the id of the plan you agreed to, and stops if anything changed since.

## 0.17.0 (2026-12-21)

Safety fixes from a full code review. Nothing new to learn; a few things to do once.

- Do once: replace the text of both daily routines with the new text (ask your Content Analyst for it). The old text could spend past your daily Apify number.
- Apify spending is now counted before anything is bought. Each daily routine may use half your daily number. A reel is never bought twice. Apify charges for reels nobody speaks in, and those are now counted too.
- Posting: right before a post is scheduled, the time is checked again. A time that has already passed is never sent, because it would publish at once.
- Connecting Edits: your agent no longer runs a command you paste. It takes only the address and the access token from it, checks both, and builds the command itself.
- Several agents and skills had a broken first few lines that could stop them loading. Fixed.
- Your caption rules now live in `reference/posting/`, where an update never replaces them. They are carried over for you.
- Updates no longer replace the map files inside your `content/`, `ads/` and `funnels/` folders. `apply` now needs a `plan` from the same day.
- Saving a graphic or rebuilding a review page can no longer delete the old one before the new one is ready.
- YouTube videos are no longer mixed up as one row in your content database.
- A new version of a trial reel is its own item. The original posted video and its card are never moved.

## 0.16.0 (2026-12-21)

- New in clipping: a review page. After the rough cuts, your clips land on one page where you watch each one, press Approve or Deny and leave a note. Type "read my review" and your notes are applied. You can also ask "put these on a review page so I can approve or deny them".
- "send clips 4, 5 and 6 to the editor" now works, and applies your notes first. On a call, Q4 means the fourth question asked.
- "cut this into longer YouTube videos" is now a real job: you get a list of stretches that stand on their own, and the ones you pick are cut for YouTube.
- "find testimonials in this call" runs from the same command. Other people's words still need their OK before you use them.
- Run /noeai-clipping with no link and it offers recordings you already have that are not clipped yet.
- If a Fathom link cannot be downloaded, it tells you to download the call from Fathom and drop the file in.

## 0.15.0 (2026-12-21)

- Fixed: `/noeai-trial-reels` now goes straight to a list of your videos worth running again as trial reels, with the numbers and the reason for each. "what trial reels can we run?" does the same.
- New first job: a new version of a video that already worked. Pick one and you get a set of changes (text hook, mirror, zoom, speed, music, a filter). Your Editor builds the copy in the Edits app, and makes more versions if you ask. New hooks for reels that got buried is still there as the second job.
- Each video in the list says whether its raw file or Edits project is on hand. A video downloaded from Instagram has its text burned in and cannot be changed.
- It looks at your last 90 days, with the last 7 days as their own block, when you ask.
- The trial reels playbook now carries the date it was last updated.

## 0.14.0 (2026-12-21)

- Fixed: breaking a video down did not save its script (the words said) on your My Content list. It does now, and every save is checked. If your rows are missing the script, tell your Content Analyst "fill in my missing scripts".
- Your daily routine is now set for 7 in the morning and asks which platforms to read (Instagram, TikTok, YouTube, any mix). Say "build the daily routine for me" and your Content Analyst sets it up, and creates it for you where the app allows.
- New: "analyze a few pieces of content" breaks down your 3 latest videos first so you can see what you get. "analyze my last 100 videos" fills in your older ones, after one clear cost line and your yes.
- Outlier score now compares a video with your normal over your last 30 videos. 3 or more is a strong video.
- Your Content Analyst now says plainly that follows, profile visits and bio link taps do not come through Zernio.
- To get the new routine, ask your Content Analyst for the updated text and replace the routine's instruction with it.

## 0.13.0 (2026-12-21)

- New agent: the Content Analyst. It reads the numbers on your own videos and tells you in plain words which hooks, formats and topics are working, which to stop, and what to make more of this week. Type "what's working" or "read my numbers". It only reads; it never posts or changes anything.
- The first time you ask, it sets up your data for you if it is not on yet. "set up my data" still works too.
- Its read is saved in `content/research/analysis/`, and your Ideator and Scripter now use it.
- Your team is now thirteen agents. Type "start my team" to add the new one.

## 0.12.0 (2026-12-21)

- Your own-content data routine now reads your videos and all their numbers from Zernio, including videos you posted by hand in the app. It no longer needs Sandcastles. For "set up my data" you need Notion, Zernio, Apify (for breakdowns) and a few videos posted.
- Outlier Score on your own videos is now worked out from your own views: a video's views divided by the middle value of your 20 videos before it on the same platform. It stays empty until you have 5 earlier videos.
- If you already created the own-content routine, type "set up my data" again and replace the routine's text with the new one.

## 0.11.0 (2026-12-21)

- Posting: connect Zernio through Composio or your own connector, either works. Ask "is my Zernio connection live?" any time.
- Posting: drop a finished video into the chat and say when ("schedule this for Friday at 11 a.m."). Your Poster makes the card, writes a caption per platform, moves it to the next free day if that one is taken, shows you the plan, and schedules only after your yes.
- Editing: "give me three options" makes three looks of one graphic for you to pick from, on your review page.
- Editing: "save this to the skill" keeps an edit rule, an edit recipe or a graphic you like in `reference/editing/`. It is yours; updates never replace it.
- Editing: "do you have access to HyperFrames?" runs a real check. A lower third (name bar) is now one of the graphics.
- Editing: you no longer need the exact words "edit it like this". Give a raw and an example and say you want that look.

## 0.10.0 (2026-12-21)

- "Edit this in the Edits app." Give your Editor a raw recording and type that. It does the whole edit inside Instagram's Edits app on your Mac: cuts the dead space and retakes, adds zooms, captions, your text hook and music. No ChatCut step.
- Connecting Edits is now a paste. In Edits: your name, Automation, Enable automation server, Claude Code, Connect, Copy. Paste it into your Editor's chat and it sets itself up. Then ask "Are you connected to Edits?"
- The review page works on an Edits edit too. Same words: "notes are in" and "approved".
- HyperFrames graphics can be placed on the Edits timeline.

## 0.9.0 (2026-12-21)

- Review page. Every cut now goes on one private page in your own Claude: the video, a strip of thumbnails, and notes you pin to the exact second. Type **notes are in** and your Editor reads them, fixes them, and puts the next version on the same link. Type **approved** when it is right. If your Claude cannot make the page, you get the review file as before.

## 0.8.0 (2026-12-21)

- Motion graphics. Your Editor can add animated graphics over a video: a pop-in card, a counter, list rows, a rating row, a follow card. They are built inside ChatCut, so there is nothing to install. If you have HyperFrames (it needs Node, Google Chrome and FFmpeg), it can make richer ones with sound.
- "Edit it like this." Give your Editor an example video you like and your raw recording. It studies the example, shows you an edit recipe, and cuts yours that way once you say yes. It copies the editing style only.
- "connect Edits" now walks you through linking Edits on a Mac, step by step. Phone only? You do the last step by hand and your agent gives you the exact settings.
- "finish it in Edits" adds captions, the text hook and music to a cut you approved.

## 0.7.3 (2026-12-21)

- The Sandcastles connect step now gives the connector address, so you do not have to hunt for it.

## 0.7.2 (2026-12-21)

- If you run ads, your Ideator now starts from them: it names the ad angles getting your cheapest results and puts ideas built on the winner at the top of your list. No ads yet? It says so in one line and carries on from your research as before.

## 0.7.1 (2026-12-21)

- The daily competitor routine can now be set up right after your first research run, before you have posted anything. Type "set up my competitor routine". Your Researcher offers it at the end of its first run.

## 0.7.0 (2026-12-18)

- New skill `noeai-update`: say "check for updates" and your agent tells you what is new and what it would change for you. Nothing changes without your yes, and your own files are never touched.

## 0.6.0 (2026-12-18)

- Setup order changed: start your team, connect your Notion, then the questions.
- Your customer guide and offer guide now also live in Notion, under a Guides tab, kept in step with the files in `reference/`.

## 0.5.1 (2026-12-18)

- Fixes from a real run of the Clipping Agent, the hook generator and raw intake. With Notion not linked, every agent now reads and updates the same `card.md` in the video's folder.

## 0.5.0 (2026-12-18)

- New agent: **Clipping Agent**. Give it a podcast, a call or a long video of yours and it finds the best moments, cuts them on your computer and hands each to the Editor.
- New skill `noeai-hook-generator`: pulls hooks that fit the video you are about to film from your own data, the Viral Hooks list and your competitors.
- New skill `noeai-raw-intake`: after you film, it matches each recording to its video, checks it against the script, flags retakes and saves how you really said things.
- Sessions are named Creative Agent Team and `<Name> Agent`.

## 0.4.0 (2026-12-18)

- The ads team: four new agents that start with the rest of your team during setup. Their work lives in numbered stage folders under `ads/`.
  - Ad Researcher searches the Meta Ad Library and saves the ads competitors keep running to a new Competitor Ads list.
  - Ad Creator writes ad copy and makes image ads through KIE.ai.
  - Ad Launcher builds ads through Meta's own connector, paused, and switches them on only with a yes.
  - Ad Analyst pulls your results and reads them with you. Drop your own rules in `ads/sops/` and it follows them.
- New app files: Meta Ads and KIE.ai.
- The Notion template has a real card template in Content Pipeline, a Competitor Ads list, and more fields on Ad Pipeline.

## 0.3.0 (2026-12-18)

From Noe's first full run-through.

- Setup shows a six-step checklist, takes a video of you talking for your voice, asks only for your own handles, and walks the Notion steps one at a time.
- New skill `noeai-analyze-content`: breaks a video down (hook, format, topic, why it worked) through Apify.
- New skill `noeai-transcribe`: turns a video link or file into text on your computer.
- The Researcher finds outliers in Sandcastles and breaks each one down with Apify. It no longer spends Sandcastles credits, and it asks for the accounts to watch on its first run.
- Trial Reels now runs the whole playbook: sorts every reel, drafts new hooks, checks each version, dips winners, keeps a ledger, and answers "what should I trial today".
- Every app file gives a sign-up link.
- The Notion template has a card template, the full set of data fields, and Noe's real cards, numbers and outliers as the examples.

## 0.2.2 (2026-12-18)

- The Notion template now has colored stages, example rows in every list, and a bonus list: Viral Hooks, over 150 hooks from recent outlier videos, each with its exact words, a fill-in template and a link to the source.
- The Scripter can pull hook options from the Viral Hooks list.
- The template link is in `apps/notion.md`.

## 0.2.0 (2026-12-18)

One folder, one command.

- The folder you download is now your workspace. There is no second folder.
- `/noeai-setup` starts your team of seven first, then builds your customer guide and offer guide from documents you drop in or from your answers.
- `apps/` has one ready file per app. In each lesson you type "connect" and the app's name.
- `routines/` holds the two data routines. Type "set up my data" and the blanks are filled in for you.

## 0.1.2 (2026-12-17)

Fixes from the first test inside the Claude desktop app, where all seven teammates started and Notion linked.

- "link my Notion" now has its own steps in the Content Agent's file, and finds the database before the lists so it cannot pick up a different database with the same name.
- Starting the team handles apps that only open five sessions at a time, and tells you what the idle teammates in your sidebar mean.
- One name for things: a database with four lists.

## 0.1.1 (2026-12-17)

Fixes from the first clean-folder test.

- Setup no longer tries to start the team from the installer folder. You open your new folder and type "start my team".
- Setup works without Notion. Link it later with "link my Notion".
- The setup questions and your reference files now match.
- Scripter: works in a set-up workspace with no card, asks for the on-screen words when you paste a transcript, and always ends with three hooks.

## 0.1.0 (2026-12-17)

First version.

- Setup skill that builds your workspace and starts the team.
- Content Agent plus seven teammates: Researcher, Ideator, Scripter, Editor, Poster, Trial Reels, DM Flow.
- Seven skills, one per teammate, and two scheduled routines for your content data and competitor outliers.
- Notion as the one place your content and ads live.

Not in this version: the ads team, and automatic app connections.
