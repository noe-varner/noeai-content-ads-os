# Data routines

A routine is a saved instruction Claude runs by itself on a schedule. There are two. Both look things up and save rows in Notion. Neither posts, messages anyone or spends Sandcastles credits. The own-content routine reads your videos and numbers from Zernio; the competitor routine reads from Sandcastles.

| Routine | What it does | File |
|---|---|---|
| Own content | puts your posted videos and their numbers into My Content | `own-content.md` |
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
5. Walk them through "Creating the routine in Claude" below, one step at a time, waiting for "done" after each.
6. Run it once by hand with them and go through "Check the first run by hand" in the routine's file.
7. Write `Competitor routine: on` in `reference/config.md` under "Data". Leave `Data routines` as it is until own content is on too.

## Creating the routine in Claude

A routine runs in Claude's cloud, not on your computer, so it keeps running with your computer off. That also means it cannot see this folder: everything it needs is inside the text you paste.

1. In the Claude desktop app, open the **Code** tab and click **Scheduled** in the sidebar. (In a browser it is the same page: https://claude.ai/code/routines)
2. Click **New task**. If it asks where it should run, choose **Cloud**.
3. **Name:** Competitor outliers
4. **Instructions:** paste the whole text your agent gave you. Nothing else goes in this box.
5. **Trigger:** choose **Schedule**, every day, early morning.
6. **Repository:** leave it empty. This routine needs no code.
7. Open **Advanced settings** and look at **Connectors**. For the competitor routine, **Notion** and **Sandcastles** must be in the list and switched on; for the own-content routine, **Notion** and **Zernio**. **Apify** too, if you said yes to automatic breakdowns. Switch off the ones it does not need.
   - A connector that is missing from the list has not been added to your Claude account yet. Add it at https://claude.ai/customize/connectors, then come back. A connector you only added inside the desktop app does not count here: it has to be on that page.
8. Click **Create**.
9. Open the routine and click **Run now**. When it finishes, open the run under **History** to read what it did, then look at your Competitor Outliers list in Notion.

Routines are included in paid Claude plans, Pro and up, and each run uses some of your plan's usage like a normal chat does. The feature is new and Claude may rename a button; if a label above does not match what you see, tell your agent what is on your screen.

If you can create the routine for them, ask first and name exactly what will be created, how often it runs, and the most it can spend in a day. Never create one without that yes.

## When the person says "set up my data"

This is run by the Content Analyst (`.claude/agents/content-analyst.md`): it is that agent's first run. If the person says it to another agent, that agent passes it on, or follows these steps itself if the Content Analyst cannot be started.

This is the data lesson: both routines. If the competitor routine is already on (`Competitor routine: on`), only add own content.

1. Ask whether they have posted at least a few videos. If not, say the own-content routine has nothing to pull yet. Offer the competitor routine alone ("set up my competitor routine") if it is not on, and stop there.
2. Check `reference/config.md`. The own-content routine needs: Notion linked, Zernio connected, their handles filled in. It does not need Sandcastles. If Zernio is not connected, follow `apps/zernio.md` first; do not stop the person for Sandcastles. The competitor routine (only if it is not on yet) needs Sandcastles and the competitor list; if those are missing, set up own content now and say the competitor routine waits for the Research lesson.
3. Read the two lines under "Research" in `reference/config.md`: `Analyse outliers automatically` and `Most videos a day`. If they are blank and Apify is connected, ask the one cost question from the `noeai-analyze-content` skill ("Ask once, then stop asking") and save the answers. If Apify is not connected, use `no` and `0` in the routines and tell the person breakdowns will stay off until they connect it (`apps/apify.md`).
4. Open each routine file that is not on yet. Fill every blank marked `<<< >>>` from `reference/config.md`: the list ids, the handles, the competitors, and the two Research answers ("Break videos down automatically" takes the yes or no; "Most videos a day" takes the number). Do not change anything else in the instruction.
5. Save the finished instructions as `routines/ready/own-content.txt` (make the folder) and `routines/ready/competitor-outliers.txt`, and show them to the person.
6. They create each routine themselves: "Creating the routine in Claude" above. In the Connectors step the own-content routine needs **Notion** and **Zernio** (or the connector hub they reach Zernio through), plus **Apify** if breakdowns are on. It does not need Sandcastles.
7. Run each once by hand with them and go through "Check the first run by hand" in each file. Then, in `reference/config.md` under "Data": write `Own content routine: on` as soon as the own-content routine has passed its check (add the line if it is not there), and `Data routines: on` once both routines are on. The Content Analyst then offers the first read of their numbers.

If the person later changes their daily number, their competitors, or turns breakdowns on or off, the routines do not know. Fill the blanks again, save new files in `routines/ready/`, and have them replace the text in each routine.
