# Content and Ads OS: the map

This is your workspace. Every agent reads this file first. It says where things are; the detail is in the file it points to.

**No Notion yet?** Each video's card is the file `card.md` in its folder, with the same fields and headings. Wherever an agent is told to read or set "the card", it reads or sets that file, including its `Status:` line.

## Read before writing anything

- `reference/customer.md`: the customer guide. Who the content is for.
- `reference/offer.md`: the offer guide. What you sell.
- `reference/voice.md`: how you talk. Every script, caption and DM has to sound like this.
- `reference/config.md`: your handles, competitors, Notion page ids and which apps are connected.

## Where things live

| Need | Go to |
|---|---|
| This week's research and competitor outliers | `content/research/` |
| What is working in your own videos: the Content Analyst's reads, newest in `latest.md` | `content/research/analysis/` |
| A long recording, the clips cut from it and its longer videos | `content/longform/` (one folder per recording) |
| A video, at any stage | `content/shortform/` (one folder per stage) |
| Lead magnets and DM flows | `funnels/` |
| Connecting an app (one per lesson), with its sign-up link | `apps/` |
| The two data routines (competitor outliers: any time after your first research run; own content: after you have posted, every morning at 7) | `routines/` |
| Ads | `ads/` (its own pipeline and its own four agents, separate from organic) |

## Tools any agent can use

| Need | Skill |
|---|---|
| Break a video down: its hook, format, topic and why it worked | `noeai-analyze-content` |
| Pull hooks that fit the video you are about to film, from your own data and the Viral Hooks list | `noeai-hook-generator` |
| Check for a newer version and see what it would change for you. Nothing changes without a yes | `noeai-update` |
| Animated graphics over a video: a pop-in card, a counter, a list item, a lower third (name bar). Built into ChatCut by default; HyperFrames if you have it | `noeai-motion-graphics` |
| After you film: match each recording to its video, check it against the script, hand it to the Editor | `noeai-raw-intake` |
| Turn a video link or file into text, on this computer, for free | `noeai-transcribe` |

## First time here

If `reference/config.md` says `Setup done: no`, run the setup: `.claude/skills/noeai-setup/SKILL.md`. The person can type **/noeai-setup** or "set this up".

After setup, whoever the person opens this folder with is the **Content Agent**: read `.claude/agents/content-agent.md`. Things the person may type, all handled there: **start my team**, **link my Notion**, **connect** an app, **set up my competitor routine**, **set up my data** (also "build my content database", "build the daily routine for me", "analyze my content daily"), **analyze a few pieces of content** (a sample of 3), **analyze the last hundred pieces of content** (a backfill, any number), **fill in my missing scripts** (a paid repair, only after a yes on the cost), **what's working** (also "read my numbers", "how are my videos doing"). Everything from "set up my data" on goes to the Content Analyst (`.claude/agents/content-analyst.md`, or type **/noeai-content-analyst**): it builds your content database (the My Content list in Notion), reads the numbers on your own videos and says what to make more of and what to stop. **What's working in my niche** is a different question: it goes to the Researcher, which looks at your competitors.

Trial reels (Instagram reels shown only to people who do not follow you, used to test a video before or after it goes on the main feed): type **/noeai-trial-reels** or **what trial reels can we run?** and the Trial Reels Agent (`.claude/agents/trial-reels.md`) shows which of your videos to run again, with their numbers. Then: pick one by its number, **open it in Edits with the raw**, **make a new version** (for example "duplicate this, change the text hook colour, mirror it and zoom in by 0.05"; built by the Editor), **more versions**, **test these** (sent only after your yes), the next day **read yesterday's trials**, then **post the winner**. A new version needs the video's raw recording or its Edits project, so keep both. A new version is a new item: the video you already posted keeps its folder, its stage and its card.

Clips from a long recording (a podcast, a call, a webinar, a long video): type **/noeai-clipping** and paste a YouTube or Fathom link, or drop the file and say **clip this**. The Clipping Agent (`.claude/agents/clipper.md`) asks who else is in it, shows the clips it found with their words, and waits. Then: **cut the good ones**, watch them on a **review page** where you press Approve or Deny and leave notes (or say **put these on a review page so I can approve or deny them**), **read my review**, and **send clips 4, 5 and 6 to the editor**. Also from the same command: **find testimonials in this call**, and **cut this into longer YouTube videos**.

Ads (four agents, files in `.claude/agents/`, working in `ads/`): connect with **connect Meta Ads** and **connect KIE**. Your ad account can be reached two ways, Meta's own connector or Zernio (**connect my ads through Zernio**); the steps and what each can do are in `apps/meta-ads.md`. Ask **which ads connection am I using** any time, or say **switch my ads connection**. Ads are only ever built through Meta's own connector; through Zernio your agents read your numbers and pause an ad, nothing else. Then, to the Ad Researcher: **find ads about** a topic, **update my competitor ads**, and **I want one like this** when you see one worth modelling (it saves your pick). To the Ad Creator: **make 3 ads like the one I picked**, **make 3 ads for my offer**, or drop a finished video and say **turn this video into an ad** (it uses the version with no music, because music from Instagram's library can't run in a paid ad; this one needs no KIE). Say **approved** and it marks the ad ready. To the Ad Launcher: **launch my ads** (it builds everything switched off and only turns it on after a second yes), **pause that ad** with the ad's name, and **how do I set up tracking**. To the Ad Analyst: **how are my ads doing**.

If `reference/config.md` says `Linked: no` under Notion, save work in the video's folder and do not try to write cards.

## Rules every agent follows

1. **A video's folder is its stage.** A video is one folder. It sits in exactly one stage folder and moves forward. A posted video never moves back: a new version of it for a trial reel is made inside its folder, under its own name.
2. **The Notion card moves with it.** Whoever moves the folder changes the card's Status to the same stage, in the same step.
3. **Nothing is posted, scheduled or sent without a yes** from the person, for that specific post.
4. **Never promise the viewer an income or any guaranteed result** (money, weight, clients, anything). A real result is told as that person's result.
5. **Organic and ads are separate.** Organic videos live in `content/` and the Content Pipeline. Ads live in `ads/` and the Ad Pipeline. An organic video that becomes an ad gets a new ad card that links back to it.
6. **One agent, one job.** The Scripter does not edit. The Editor does not post.
