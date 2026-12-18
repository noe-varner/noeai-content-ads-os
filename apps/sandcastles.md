# Connect Sandcastles

## What it is for
Finds which videos are beating the average, for your own account and the accounts you watch. The Researcher reads it; it does not post anything.

Sandcastles finds the videos. A second app, Apify, reads each one so it can be broken down (see `apify.md`).

## What you do
1. Make a Sandcastles account: https://sandcastles.ai/?ref=noe
2. Open your AI app's settings, find **Connectors**, and add Sandcastles. If it is not in the list, Sandcastles shows its connector address in its own settings, under integrations; paste that in as a custom connector. Approve it in the browser.
3. Come back and tell your agent it is done.

You do not need to add anyone to your watchlist yourself. The watchlist is the list of accounts Sandcastles follows for you. Your Researcher asks you who to watch the first time it runs and adds them with your yes.

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It calls Sandcastles' connection check, which also says which plan you are on, then lists your watchlist. It adds and removes nothing during the check.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: research from video links you paste, with their views and date.

## What gets written down
In `reference/config.md`, under "Apps connected": `Sandcastles (research): yes`.

## More
Your agents only use what your Sandcastles plan already includes: your watchlist, searching, and each video's numbers. Nothing they do costs extra. Sandcastles also sells its own video analysis for credits. Your agents never use it and never ask you to; breakdowns go through Apify. How research works is in the `noeai-shortform-research` skill.
