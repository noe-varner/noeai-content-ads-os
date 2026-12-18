# Data routines

A routine is a saved instruction Claude runs by itself on a schedule. There are two. Both look things up and save rows in Notion. Neither posts, messages anyone or spends Sandcastles credits.

| Routine | What it does | File |
|---|---|---|
| Own content | puts your posted videos and their numbers into My Content | `own-content.md` |
| Competitor outliers | puts winning videos from the accounts you watch into Competitor Outliers | `competitor-outliers.md` |

**Breakdowns.** A breakdown is a video's hook, format, topic and call to action, read with Apify at about 8 cents a video from your own Apify balance. If you said yes to automatic breakdowns, both routines break down the new videos they find, and together they never do more in a day than the number you chose. If you said no, or Apify is not connected, they only save the videos and their numbers, and cost nothing.

Set these up after you have posted. Before that there is nothing of yours to pull.

## When the person says "set up my data"

1. Ask whether they have posted at least a few videos. If not, say the routines have nothing to pull yet and stop.
2. Check `reference/config.md`: Notion is linked, Sandcastles is connected, and their handles and competitors are filled in. If one is missing, say which and stop. An empty competitor list means the Researcher has not had its first run; that comes first.
3. Read the two lines under "Research" in `reference/config.md`: `Analyse outliers automatically` and `Most videos a day`. If they are blank and Apify is connected, ask the one cost question from the `noeai-analyze-content` skill ("Ask once, then stop asking") and save the answers. If Apify is not connected, use `no` and `0` in the routines and tell the person breakdowns will stay off until they connect it (`apps/apify.md`).
4. Open each routine file. Fill every blank marked `<<< >>>` from `reference/config.md`: the list ids, the handles, the competitors, and the two Research answers ("Break videos down automatically" takes the yes or no; "Most videos a day" takes the number). Do not change anything else in the instruction.
5. Save the two finished instructions as `routines/ready/own-content.txt` (make the folder) and `routines/ready/competitor-outliers.txt`, and show them to the person.
6. They create the routine themselves in Claude and paste the text. Tell them which connectors the routine needs where it runs: Notion and Sandcastles always, Apify if breakdowns are on, Zernio if they want their private numbers filled. If you can create a routine for them, ask first and name exactly what will be created, how often it runs, and the most it can spend in a day.
7. Run each once by hand with them and go through "Check the first run by hand" in each file. Then write `Data routines: on` in `reference/config.md`.

If the person later changes their daily number or turns breakdowns on or off, the routines do not know. Fill the blanks again, save new files in `routines/ready/`, and have them replace the text in each routine.
