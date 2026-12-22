# Data routines

A routine is a saved instruction Claude runs by itself on a schedule. There are two. Both look things up and save rows in Notion. Neither posts, messages anyone or spends Sandcastles credits. The own-content routine reads your videos and numbers from Zernio; the competitor routine reads from Sandcastles.

| Routine | What it does | File |
|---|---|---|
| Own content | every morning at 7: puts your posted videos and their numbers into your content database (the My Content list), breaks down the new ones, refreshes the numbers on the rest | `own-content.md` |
| Competitor outliers | every morning at 6: puts winning videos from the accounts you watch into Competitor Outliers | `competitor-outliers.md` |

**Breakdowns.** A breakdown is a video's hook, format, topic and call to action, read with Apify at about 8 cents a video from your own Apify balance. Apify charges for every reel it reads, including one nobody speaks in. Breakdowns are Instagram reels only. If you said yes to automatic breakdowns, each routine breaks down the new reels it finds: only reels posted in the last 30 days, from your chosen accounts (own content) or from accounts still on your competitor list and watchlist (competitor outliers). Older rows are broken down only when you ask in a chat. Your daily number is the most the two routines may break down in a day, split in two: the own-content routine may use half of it (rounded down) and the competitor routine the other half (rounded up). *Why a split: the routines run by themselves and cannot talk to each other, so each keeps to its own share.* With a daily number of 1, only the competitor routine breaks anything down. A breakdown asked for in a chat is outside the daily number: it has its own cost line, which shows the day's total, and its own yes. If you said no, or Apify is not connected, they only save the videos and their numbers, and cost nothing. The own-content routine also breaks nothing down, and costs nothing, when Instagram is not one of the platforms you chose for it.

**When each one can start.** The two do not start together:

- **Competitor outliers** can start right after your Researcher's first run. It needs none of your own posts, only the accounts you chose to watch.
- **Own content** waits until you have posted a few videos. Before that there is nothing of yours to pull. It is added in the data lesson, by your Content Analyst, which then reads those numbers and tells you what is working.

## When the person says "set up my competitor routine"

This sets up the competitor outliers routine only. They do not need to have posted anything.

1. Check `reference/config.md`: Notion is linked, Sandcastles is connected, and the competitor list under "Competitors" is filled in. If one is missing, say which and stop. An empty competitor list means the Researcher has not had its first run; that comes first ("what is working in my niche").
2. Read the two lines under "Research": `Analyse outliers automatically` and `Most videos a day`. If they are blank and Apify is connected, ask the one cost question from the `noeai-analyze-content` skill ("Ask once, then stop asking") and save the answers. If Apify is not connected, use `no` and `0` and tell the person breakdowns stay off until they connect it (`apps/apify.md`).
3. Open `routines/competitor-outliers.md`. Fill every blank marked `<<< >>>` from `reference/config.md`. Their own handles may be `none`: write `none`, never leave the blank. Do not change anything else in the instruction.
4. Save the finished instruction as `routines/ready/competitor-outliers.txt` (make the folder) and show it to the person in one block they can copy.
5. Walk them through "Creating the routine in Claude" below, one step at a time, waiting for "done" after each. If your app has a tool for creating routines, you may create it for them instead: "If the agent can create the routine itself" below.
6. Run it once by hand with them and go through "Check the first run by hand" in the routine's file.
7. Write `Competitor routine: on` in `reference/config.md` under "Data". Leave `Data routines` as it is until own content is on too.

## Creating the routine in Claude

A routine runs in Claude's cloud, not on your computer, so it keeps running with your computer off. That also means it cannot see this folder: everything it needs is inside the text you paste.

1. In the Claude desktop app, open the **Code** tab and click **Scheduled** in the sidebar. (In a browser it is the same page: https://claude.ai/code/routines)
2. Click **New task**. If it asks where it should run, choose **Cloud**.
3. **Name:** `Competitor outliers` for the competitor routine. `own content` for the own-content routine. If a routine with that name is already in the list, do not make a second one: open it and replace its instructions.
4. **Instructions:** paste the whole text your agent gave you. Nothing else goes in this box.
5. **Trigger:** choose **Schedule**, every day. For own content, 7 in the morning, your time. For competitor outliers, 6 in the morning.
6. **Repository:** leave it empty. This routine needs no code.
7. Open **Advanced settings** and look at **Connectors**. For the competitor routine, **Notion** and **Sandcastles** must be in the list and switched on; for the own-content routine, **Notion** and **Zernio** (or **Composio**, if that is how you reach Zernio: keep it switched on). **Apify** too, if you said yes to automatic breakdowns. Switch off the ones it does not need.
   - A connector that is missing from the list has not been added to your Claude account yet. Add it at https://claude.ai/customize/connectors, then come back. A connector you only added inside the desktop app does not count here: it has to be on that page.
8. Click **Create**.
9. Open the routine and click **Run now**. When it finishes, open the run under **History** to read what it did, then look at the list it fills in Notion (Competitor Outliers, or My Content).

Routines are included in paid Claude plans, Pro and up, and each run uses some of your plan's usage like a normal chat does. The feature is new and Claude may rename a button; if a label above does not match what you see, tell your agent what is on your screen.

## If the agent can create the routine itself

Some apps give the agent a tool for creating routines (also called scheduled tasks). If yours has one, the agent may create the routine for the person, so they paste nothing. If it has none, hand over the text and walk them through "Creating the routine in Claude" above, as before.

Each routine has its own statement and needs its own yes. Before creating one, say its statement exactly, filled in, and wait for a yes. A yes to one routine is never a yes to the other.

**Own content:**

> "I can create this for you. Here is exactly what I will make:
> - **One cloud routine named "own content".**
> - **When it runs:** every day at 7 in the morning, <their time zone>.
> - **What it does:** reads your <platforms> posts from Zernio, adds your new videos to your content database (the My Content list in Notion), and refreshes the numbers on the rest. <If breakdowns are on: Every morning it also breaks down, without asking, the Instagram reels you posted in the last 30 days on those accounts that have no breakdown yet, newest first. On the first days that includes reels already up to 30 days old. It never breaks down anything older; that is a backfill you ask for, with its own yes.> It posts nothing and messages nobody.
> - **Connectors it needs:** Notion and Zernio<, and Apify for breakdowns>.
> - **The most it can spend in a day:** <half the daily number, rounded down> videos × about 8 cents = about $<X>, from your own Apify balance. <Or: nothing, breakdowns are off. Or: nothing, breakdowns are Instagram reels only and Instagram is not one of the platforms you chose.>
> Create it?"

**Competitor outliers:**

> "I can create this for you. Here is exactly what I will make:
> - **One cloud routine named "Competitor outliers".**
> - **When it runs:** every day at 6 in the morning, <their time zone>.
> - **What it does:** looks through the new videos of the <number> accounts on your competitor list in Sandcastles and saves the ones that did unusually well to your Competitor Outliers list in Notion. <If breakdowns are on: Every morning it also breaks down, without asking, the Instagram reels in that list that were posted in the last 30 days by one of those accounts and have no breakdown yet, most viewed first. That can include rows saved before today. It never breaks down an older video, or one from an account you have taken off your competitor list or watchlist.> It spends no Sandcastles credits, posts nothing and messages nobody.
> - **Connectors it needs:** Notion and Sandcastles<, and Apify for breakdowns>.
> - **The most it can spend in a day:** <half the daily number, rounded up> videos × about 8 cents = about $<X>, from your own Apify balance. <Or: nothing, breakdowns are off.>
> Create it?"

Rules:

1. **Never create one without the yes to its own statement.** A routine keeps running and can spend money every day, so the person agrees to the exact thing first.
2. **Look before you create.** List the routines that already exist and look for the name (`own content`, or `Competitor outliers`). If one with that name is there, do not create another: show it and ask whether to replace its text. If you cannot list them, do not create anything: hand over the text and have the person look under **Scheduled** first. *Why: two copies each buy up to the routine's share, so the day's spend can double. Nothing inside a routine can stop that.*
3. Its instruction is the filled text from `routines/ready/`, pasted whole. Change nothing in it.
4. It should run in the cloud, so it works with their computer off. If your tool can only create one that runs on this computer, say so before they answer: "This one only runs while your computer is on and this app is open. For one that runs with your computer off, create it in the cloud with the steps above."
5. A cloud routine only has the connectors on the person's Claude account (https://claude.ai/customize/connectors). After creating it, check its connector list. If one it needs is missing, say which and how to add it; do not call the setup finished.
6. **Call the create tool once.** If it fails, times out, or you cannot tell from the answer whether the routine was created, do not call it again. List the routines again. If the name is there, it was created: carry on from rule 5. If the name is not there, say so and ask the person whether to try once more. If you cannot list them, or a second try is also unclear, stop: ask the person to open **Scheduled** and tell you what is there before anything else is created, by you or by hand. *Why: the first call may have worked even though the answer was lost, and a retry or a hand-made copy would make a second routine that spends every day.*
7. Never say a routine exists unless you can see it in the list. Never leave two routines with the same name: if you see two, tell the person which one to delete.
8. Then run it once and do "Check the first run by hand" with them, the same as when they create it themselves.

## When the person says "set up my data"

The same setup starts when they say "build my content database", "build the daily routine for me", "can you build the daily routine for me please" or "analyze my content daily".

This is run by the Content Analyst (`.claude/agents/content-analyst.md`): it is that agent's first run. If the person says it to another agent, that agent passes it on, or follows these steps itself if the Content Analyst cannot be started.

This is the data lesson: both routines. If the competitor routine is already on (`Competitor routine: on`), only add own content.

1. Ask whether they have posted at least a few videos. If not, say the own-content routine has nothing to pull yet. Offer the competitor routine alone ("set up my competitor routine") if it is not on, and stop there.
2. Check `reference/config.md`. The own-content routine needs: Notion linked, Zernio connected, their handles filled in. It does not need Sandcastles. If Zernio is not connected, follow `apps/zernio.md` first; do not stop the person for Sandcastles. The competitor routine (only if it is not on yet) needs Sandcastles and the competitor list; if those are missing, set up own content now and say the competitor routine waits for the Research lesson.
3. Ask which platforms the own-content routine should read, unless `Own content platforms` under "Data" in `reference/config.md` is already filled: "Which platforms should I read: Instagram, TikTok, YouTube, or a mix? If you post the same video everywhere, one is enough." Offer only platforms they have a handle for and an account connected in Zernio. Save the answer on that line. The routine reads only those.
4. Read the two lines under "Research" in `reference/config.md`: `Analyse outliers automatically` and `Most videos a day`. If they are blank and Apify is connected, ask the one cost question from the `noeai-analyze-content` skill ("Ask once, then stop asking") and save the answers. If Apify is not connected, use `no` and `0` in the routines and tell the person breakdowns will stay off until they connect it (`apps/apify.md`).
5. Open each routine file that is not on yet. Fill every blank marked `<<< >>>` from `reference/config.md`: the list ids, the handles, the platforms ("Which platforms"), the competitors, and the two Research answers ("Break videos down automatically" takes the yes or no; "Most videos a day" takes the whole daily number in both routines: each routine works out its own half). Do not change anything else in the instruction.
6. Save the finished instructions as `routines/ready/own-content.txt` (make the folder) and `routines/ready/competitor-outliers.txt`.
7. Create each routine. If your app has a tool for creating routines or scheduled tasks, follow "If the agent can create the routine itself" above: say that routine's own statement, wait for its yes, then create it: `own content` every day at 7 in the morning their time, `Competitor outliers` every day at 6. One statement and one yes for each routine. If it has no such tool, show them the text in one block and they create it themselves: "Creating the routine in Claude" above. Either way the own-content routine needs **Notion** and **Zernio** (or the connector hub they reach Zernio through), plus **Apify** if breakdowns are on. It does not need Sandcastles.
8. Run each once by hand with them and go through "Check the first run by hand" in each file. Then, in `reference/config.md` under "Data": write `Own content routine: on` as soon as the own-content routine has passed its check (add the line if it is not there), and `Data routines: on` once both routines are on. The Content Analyst then offers the first read of their numbers.

## When the person changes the daily number, or turns breakdowns on or off

Also "stop automatic breakdowns", "stop spending on Apify", "raise my daily number". Any agent that hears it follows these steps. *Why: a cloud routine cannot read `reference/config.md`. Both values are written inside each routine's own instruction, on the lines "Break videos down automatically:" and "Most videos a day". Changing the config alone changes nothing: the routine keeps buying every morning.*

1. Write the new answers on the two lines under "Research" in `reference/config.md`.
2. For each routine that is on (under "Data"), change the same two lines in the live routine. Change nothing else in it.
   - **Your app has a tool that can read and update a routine:** read the routine's instruction, replace only those two lines' values, save it, then read it back and check both lines show the new values. A higher number or turning breakdowns on raises what the routine can spend, so say the routine's statement from "If the agent can create the routine itself" with the new numbers and wait for a yes first. A lower number or turning breakdowns off needs no second yes.
   - **It has no such tool, or the read-back does not show the new values:** give the person the two exact lines to put in, and where: "Open the **Code** tab, click **Scheduled**, open **<routine name>**, and in its instructions replace these two lines: ..." Then say, with the old values filled in: "Until you change it, <routine name> keeps breaking down up to <its old share> videos a day, about $<X>." Ask them to say "done".
3. Save the same change in `routines/ready/` so the files match the live routines.
4. Tell the person which routines were changed and checked, and which still wait for them. Never say breakdowns are off, or the number is changed, for a routine you have not read back or they have not confirmed.

If they change their platforms, handles or competitors instead: fill the blanks again, save new files in `routines/ready/`, and replace each routine's instruction the same way (tool with read-back, or by hand), with the same warning that the routine works from the old values until it is replaced.
