# Data routines

A routine is a saved instruction Claude runs by itself on a schedule. There are two. Both look things up and save rows in Notion. Neither posts, messages anyone or spends Sandcastles credits. The own-content routine reads your videos and numbers from Zernio; the competitor routine reads from Sandcastles.

| Routine | What it does | File |
|---|---|---|
| Own content | every morning at 7: puts your posted videos and their numbers into your content database (the My Content list), breaks down the new ones, refreshes the numbers on the rest | `own-content.md` |
| Competitor outliers | puts winning videos from the accounts you watch into Competitor Outliers | `competitor-outliers.md` |

**Breakdowns.** A breakdown is a video's hook, format, topic and call to action, read with Apify at about 8 cents a video from your own Apify balance. If you said yes to automatic breakdowns, both routines break down the new videos they find, and together they never do more in a day than the number you chose. If you said no, or Apify is not connected, they only save the videos and their numbers, and cost nothing.

**When each one can start.** The two do not start together:

- **Competitor outliers** can start right after your Researcher's first run. It needs none of your own posts, only the accounts you chose to watch.
- **Own content** waits until you have posted a few videos. Before that there is nothing of yours to pull. It is added in the data lesson, by your Content Analyst, which then reads those numbers and tells you what is working.

## When the person says "set up my competitor routine"

This sets up the competitor outliers routine only. They do not need to have posted anything.

1. Check `reference/config.md`: Notion is linked, Sandcastles is connected, and the competitor list under "Research" is filled in. If one is missing, say which and stop. An empty competitor list means the Researcher has not had its first run; that comes first ("what is working in my niche").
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
3. **Name:** `Competitor outliers` for the competitor routine. `own content` for the own-content routine.
4. **Instructions:** paste the whole text your agent gave you. Nothing else goes in this box.
5. **Trigger:** choose **Schedule**, every day. For own content, 7 in the morning, your time. For competitor outliers, early morning.
6. **Repository:** leave it empty. This routine needs no code.
7. Open **Advanced settings** and look at **Connectors**. For the competitor routine, **Notion** and **Sandcastles** must be in the list and switched on; for the own-content routine, **Notion** and **Zernio**. **Apify** too, if you said yes to automatic breakdowns. Switch off the ones it does not need.
   - A connector that is missing from the list has not been added to your Claude account yet. Add it at https://claude.ai/customize/connectors, then come back. A connector you only added inside the desktop app does not count here: it has to be on that page.
8. Click **Create**.
9. Open the routine and click **Run now**. When it finishes, open the run under **History** to read what it did, then look at the list it fills in Notion (Competitor Outliers, or My Content).

Routines are included in paid Claude plans, Pro and up, and each run uses some of your plan's usage like a normal chat does. The feature is new and Claude may rename a button; if a label above does not match what you see, tell your agent what is on your screen.

## If the agent can create the routine itself

Some apps give the agent a tool for creating routines (also called scheduled tasks). If yours has one, the agent may create the routine for the person, so they paste nothing. If it has none, hand over the text and walk them through "Creating the routine in Claude" above, as before.

Before creating anything, say exactly this, filled in, and wait for a yes:

> "I can create this for you. Here is exactly what I will make:
> - **One cloud routine named "own content".**
> - **When it runs:** every day at 7 in the morning, <their time zone>.
> - **What it does:** reads your <platforms> posts from Zernio, breaks down each new video, and refreshes the numbers on the rest, in your content database (the My Content list in Notion). It posts nothing and messages nobody.
> - **Connectors it needs:** Notion and Zernio<, and Apify for breakdowns>.
> - **The most it can spend in a day:** <daily number> videos × about 8 cents = about $<X>, from your own Apify balance. <Or: nothing, breakdowns are off.>
> Create it?"

Rules:

1. **Never create one without that yes.** A routine keeps running and can spend money every day, so the person agrees to the exact thing first.
2. Create **one** routine, named `own content` (or `Competitor outliers` for the competitor routine). Check first that one with that name does not already exist; if it does, show it and ask whether to replace its text. *Why: two copies would break videos down twice and double the spend.*
3. Its instruction is the filled text from `routines/ready/`, pasted whole. Change nothing in it.
4. It should run in the cloud, so it works with their computer off. If your tool can only create one that runs on this computer, say so before they answer: "This one only runs while your computer is on and this app is open. For one that runs with your computer off, create it in the cloud with the steps above."
5. A cloud routine only has the connectors on the person's Claude account (https://claude.ai/customize/connectors). After creating it, check its connector list. If one it needs is missing, say which and how to add it; do not call the setup finished.
6. If the tool fails or you are not sure it was created, say so and fall back to handing over the text. Never say a routine exists unless you can see it in the list.
7. Then run it once and do "Check the first run by hand" with them, the same as when they create it themselves.

## When the person says "set up my data"

The same setup starts when they say "build my content database", "build the daily routine for me", "can you build the daily routine for me please" or "analyze my content daily".

This is run by the Content Analyst (`.claude/agents/content-analyst.md`): it is that agent's first run. If the person says it to another agent, that agent passes it on, or follows these steps itself if the Content Analyst cannot be started.

This is the data lesson: both routines. If the competitor routine is already on (`Competitor routine: on`), only add own content.

1. Ask whether they have posted at least a few videos. If not, say the own-content routine has nothing to pull yet. Offer the competitor routine alone ("set up my competitor routine") if it is not on, and stop there.
2. Check `reference/config.md`. The own-content routine needs: Notion linked, Zernio connected, their handles filled in. It does not need Sandcastles. If Zernio is not connected, follow `apps/zernio.md` first; do not stop the person for Sandcastles. The competitor routine (only if it is not on yet) needs Sandcastles and the competitor list; if those are missing, set up own content now and say the competitor routine waits for the Research lesson.
3. Ask which platforms the own-content routine should read, unless `Own content platforms` under "Data" in `reference/config.md` is already filled: "Which platforms should I read: Instagram, TikTok, YouTube, or a mix? If you post the same video everywhere, one is enough." Offer only platforms they have a handle for and an account connected in Zernio. Save the answer on that line. The routine reads only those.
4. Read the two lines under "Research" in `reference/config.md`: `Analyse outliers automatically` and `Most videos a day`. If they are blank and Apify is connected, ask the one cost question from the `noeai-analyze-content` skill ("Ask once, then stop asking") and save the answers. If Apify is not connected, use `no` and `0` in the routines and tell the person breakdowns will stay off until they connect it (`apps/apify.md`).
5. Open each routine file that is not on yet. Fill every blank marked `<<< >>>` from `reference/config.md`: the list ids, the handles, the platforms ("Which platforms"), the competitors, and the two Research answers ("Break videos down automatically" takes the yes or no; "Most videos a day" takes the number). Do not change anything else in the instruction.
6. Save the finished instructions as `routines/ready/own-content.txt` (make the folder) and `routines/ready/competitor-outliers.txt`.
7. Create each routine. If your app has a tool for creating routines or scheduled tasks, follow "If the agent can create the routine itself" above: say what will be created, wait for the yes, create one routine named `own content`, every day at 7 in the morning their time. If it has no such tool, show them the text in one block and they create it themselves: "Creating the routine in Claude" above. Either way the own-content routine needs **Notion** and **Zernio** (or the connector hub they reach Zernio through), plus **Apify** if breakdowns are on. It does not need Sandcastles.
8. Run each once by hand with them and go through "Check the first run by hand" in each file. Then, in `reference/config.md` under "Data": write `Own content routine: on` as soon as the own-content routine has passed its check (add the line if it is not there), and `Data routines: on` once both routines are on. The Content Analyst then offers the first read of their numbers.

If the person later changes their daily number, their platforms, their competitors, or turns breakdowns on or off, the routines do not know. Fill the blanks again, save new files in `routines/ready/`, and have them replace the text in each routine.
