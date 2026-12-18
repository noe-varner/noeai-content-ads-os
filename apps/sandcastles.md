# Connect Sandcastles

## What it is for
Shows which videos are beating the average, for your own account and the accounts you watch. The Researcher reads it; it does not post anything.

## What you do
1. Make a Sandcastles account and add your own channels and your competitors to your watchlist.
2. Add Sandcastles in your AI app's connector settings and approve it in the browser.
3. Type: **connect Sandcastles**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It calls Sandcastles' connection check, which also says which plan you are on, then lists your watchlist and compares it with the competitors in `reference/config.md`. It tells you about any that are missing and asks before adding one.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: research from video links you paste, with their views and date.

## What gets written down
In `reference/config.md`, under "Apps connected": `Sandcastles (research): yes`.

## More
What costs credits and what is free is in the `noeai-shortform-research` skill. The agent asks before anything that spends credits.
