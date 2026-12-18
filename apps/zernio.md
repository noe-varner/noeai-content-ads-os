# Connect Zernio

## What it is for
Posts one video to several channels at once, and schedules it. Used by the Poster and by Trial Reels.

## What you do
1. Make a Zernio account here: https://zernio.com/?utm_source=youtube&utm_medium=video&utm_campaign=noe Then connect your channels inside Zernio.
2. Add Zernio in your AI app's connector settings. The address is `https://mcp.zernio.com/v2/mcp`. Approve it in the browser.
3. Type: **connect Zernio**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It lists your connected channels and shows them to you by name. It posts nothing.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: captions and a posting plan (day, time, caption per channel) that you post by hand.

## What gets written down
In `reference/config.md`, under "Apps connected": `Zernio (posting): yes`.

## More
How posts are built is in the `noeai-shortform-poster` skill, `references/zernio.md`. Nothing is posted or scheduled without your yes for that specific post.
