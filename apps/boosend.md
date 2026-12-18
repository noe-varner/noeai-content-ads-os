# Connect Boosend

## What it is for
Watches your Instagram comments and sends the DM when someone comments your keyword.

## What you do
1. Make a Boosend account here: https://boosend.ai?ref=noevarner1y2mcm Then connect your Instagram inside Boosend.
2. Add Boosend in your AI app's connector settings. The address is `https://mcp.boosend.ai/mcp/server`. Sign in through the browser.
3. Type: **connect Boosend**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It lists your connected Instagram account and your existing flows. It builds and switches on nothing.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: the lead magnet and the full flow written out, for you to build in Boosend by hand.

## What gets written down
In `reference/config.md`, under "Apps connected": `Boosend (DM flows): yes`.

## More
How flows are built is in the `noeai-dm-flow` skill, `references/boosend.md`. A flow stays a draft until you approve it.
