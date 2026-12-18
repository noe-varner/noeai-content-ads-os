# Data routines

A routine is a saved instruction Claude runs by itself on a schedule. There are two. Both only look things up and save rows in Notion. Neither posts, messages anyone or spends Sandcastles credits.

| Routine | What it does | File |
|---|---|---|
| Own content | puts your posted videos and their numbers into My Content | `own-content.md` |
| Competitor outliers | puts winning videos from the accounts you watch into Competitor Outliers | `competitor-outliers.md` |

Set these up after you have posted. Before that there is nothing of yours to pull.

## When the person says "set up my data"

1. Ask whether they have posted at least a few videos. If not, say the routines have nothing to pull yet and stop.
2. Check `reference/config.md`: Notion is linked, Sandcastles is connected, and their handles and competitors are filled in. If one is missing, say which and stop.
3. Open each routine file. Fill every blank marked `<<< >>>` from `reference/config.md`. Do not change anything else in the instruction.
4. Save the two finished instructions as `routines/ready/own-content.txt` (make the folder) and `routines/ready/competitor-outliers.txt`, and show them to the person.
5. They create the routine themselves in Claude and paste the text. If you can create a routine for them, ask first and name exactly what will be created and how often it runs.
6. Run each once by hand with them and check rows landed in Notion. Then write `Data routines: on` in `reference/config.md`.
