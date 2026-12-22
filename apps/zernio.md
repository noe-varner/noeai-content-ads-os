# Connect Zernio

## What it is for
Posts one video to several channels at once, and schedules it. Used by the Poster and by Trial Reels. It also gives the own-content routine your videos and their numbers, which your Content Analyst sets up and then reads from Notion.

It can also be a second way for your ads agents to reach your Meta ad account: the Ad Analyst can read your ad numbers through it and the Ad Launcher can pause an ad through it. They do not build ads or switch ads on through Zernio. That part is set up separately, in `apps/meta-ads.md` (you type **connect my ads through Zernio**).

## What you do

**First, in Zernio (both ways need this):**

1. Make a Zernio account here: https://zernio.com/?utm_source=youtube&utm_medium=video&utm_campaign=noe
2. Inside Zernio, open **Connections**, choose **New connection**, pick a channel (Instagram, TikTok, YouTube, LinkedIn) and click Allow on that channel's own page. Do this once for every channel you post to.

**Then connect Zernio to your AI app. Pick one way. Both work the same once connected.**

**Way A: through Composio.** Composio is a connector hub: one connector in your AI app that reaches many apps. Use this way if you already have Composio, or want one connector for everything.

1. Add the Composio connector in your AI app's connector settings and sign in. If you have not set up Composio before, the Composio lesson walks through it; on Composio's own pages, follow Composio's own screen.
2. Inside Composio, search for **Zernio** and click **Connect**. Sign in to Zernio when it asks.
3. It asks what your agents may do. Choose **read and write** so an agent can schedule posts. With read only, an agent can see your channels and numbers but cannot post. Then click **Authorize**.
4. Type: **connect Zernio**

**Way B: Zernio's own connector.** Use this way if you do not use Composio.

1. Add Zernio in your AI app's connector settings. The address is `https://mcp.zernio.com/v2/mcp`. Approve it in the browser. (If you added Zernio a while ago with the older address `https://mcp.zernio.com/mcp`, it keeps working until March 7, 2027. Change it to the new address before then.)
2. Type: **connect Zernio**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
The same check runs whether you type **connect Zernio** or ask **is my Zernio connection live?**

1. **Test.** It looks for Zernio among its tools: Zernio's own tools, or Zernio inside Composio (found with Composio's search tool, run with Composio's run tool).
2. **List.** It asks Zernio for your connected accounts and shows each one by platform and handle, like this:

```
Zernio is connected, through Composio.
Your accounts:
- Instagram: yourhandle
- TikTok: yourhandle
- YouTube: yourchannel
- LinkedIn: Your Name
Nothing was posted.
```

It posts nothing. If a channel you post to is missing from the list, connect it inside Zernio (step 2 at the top) and ask again.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: captions and a posting plan (day, time, caption per channel) that you post by hand.

## What gets written down
In `reference/config.md`, under "Apps connected": `Zernio (posting): yes, through Composio` or `Zernio (posting): yes, direct`. *Why the way is written down: the agent reaches Zernio differently on each, and this saves it from guessing next time.*

Connecting your ad account through Zernio is written down separately, under "Ads" in the same file, as `Ads route: Zernio`. `apps/meta-ads.md` says how.

## More
How posts are built is in the `noeai-shortform-poster` skill, `references/zernio.md`. Nothing is posted or scheduled without your yes for that specific post.
