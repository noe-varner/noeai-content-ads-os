# Connect Notion

## What it is for
Your Content & Ads OS database: the pipeline for your videos, your content data, your competitor outliers and your ads.

## What you do
1. Duplicate the Content & Ads OS template into your Notion. Template link: https://brave-lynx-ec0.notion.site/noeai-content-ads-os?v=4391bae02eff8103860c000c07543b6c (open it, click Duplicate at the top right)
2. Add Notion in your AI app's connector settings and approve it in the browser. Give it access to the page you just duplicated.
3. Type: **link my Notion**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It finds the Content & Ads OS database, then the four lists inside it, and reads one card back from Content Pipeline.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: everything, saved in your folder in place of Notion cards.

## What gets written down
In `reference/config.md`, under "Apps connected": `Notion: yes`.

## More
The exact steps the agent follows are under "Linking Notion" in `.claude/agents/content-agent.md`.
