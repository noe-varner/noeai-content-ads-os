# Connect Apify

## What it is for
Reads an Instagram reel and gives back what was said and what was written on screen, so your Researcher can break down why a video worked: its hook, format and topic. Used by the Researcher, through the `noeai-analyze-content` skill, and by the data routines your Content Analyst sets up, if you said yes to automatic breakdowns.

Your Ad Researcher uses it too, to pull competitors' ads from the Meta Ad Library. It reads the price from Apify before each search and asks you first.

Apify is pay-as-you-go. A breakdown costs about 8 cents a video, paid from your own Apify balance, and only for videos it reads successfully. You choose the most videos the daily routines may do in a day.

## What you do
1. Make an Apify account: https://www.apify.com?fpr=t2wk7f
2. Add Apify in your AI app's connector settings. The address is `https://mcp.apify.com`. Approve it in the browser.
3. Type: **connect Apify**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It looks up one program on Apify by name (Apify calls its programs "actors"): `afanasenko/instagram-reel-script-extractor`, the one that reads reels. Looking it up (`fetch-actor-details`) is free and reads no video. Then it asks you two questions, once: whether the daily routines should break down new videos automatically, and the most videos they may do in a day (10 is a good start).

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: finding your competitors' best videos with links and numbers, and breaking a video down from a transcript you paste or one made for free on your computer with the `noeai-transcribe` skill.

## What gets written down
In `reference/config.md`:
- under "Apps connected": `Apify (video breakdowns): yes`
- under "Research": `Analyse outliers automatically: yes` (or `no`) and `Most videos a day: 10` (your number)

## More
How a breakdown is made is in the `noeai-analyze-content` skill. The agent sets a spending limit on every run, counts every reel it sends, including one nobody speaks in, because Apify charges for those too, and tells you what was spent at the end of each run. Your daily number limits the two daily routines (each may use half of it). In a chat the agent always tells you the cost and how many videos were sent that day, and waits for your yes.

You can change either answer any time by telling your agent. Both answers are also written inside each routine, and a routine cannot read this folder, so the agent changes the routines too and checks them, or gives you the exact lines to change (`routines/CONTEXT.md`, "When the person changes the daily number, or turns breakdowns on or off"). Until a routine is changed it keeps spending as before.
