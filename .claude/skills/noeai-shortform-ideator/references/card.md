# The card and its folder

One video is two things that always match: a page in the **Content Pipeline** list in Notion (the card) and a folder in `content/shortform/`. Whoever moves the folder changes the card's Status in the same step.

Find the Content Pipeline by the id in `reference/config.md`. Use whatever Notion connection the person's AI app has. The list has a default template called **New video**. Make every new card from it (if your Notion tool can apply a template, use the default one; if it cannot, open the template, copy its layout into the new card and fill it in). Never edit the template. Cards that start with EXAMPLE are Noe's own videos, there to show a filled-in card; never count them as the person's.

## The folder

`content/shortform/1-idea/YYYY-MM-DD-short-title/`, dated the day the idea was picked. Inside:

- `notes.md`: the card's link, the idea in one line, and anything worth remembering.
- `raw/` and `export/`: leave empty. Files the person sent with the idea go in `raw/`.

The Ideator uses two stages only:

| Folder | Status | Means |
|---|---|---|
| `1-idea/` | Idea | Picked, being prepared |
| `2-prep/` | Prep | Prepared, waiting for the Scripter |

A killed idea goes to `9-dead/` with Status Dead and one line in `notes.md` saying why. Never delete a folder.

## Fields to set on a new card

| Field | Value |
|---|---|
| Title | The idea in plain words, short |
| Status | Idea |
| Format | The one they chose, from the options already on the list. Do not add options |
| Topic | The customer problem it speaks to, in a few words |
| Lane | Main feed |

Set later, during prep: **Reference Video URL** (after their yes) and **Lead Magnet URL** (only if the resource exists). Leave every other field for the agent that owns it.

## The page

Keep the headings exactly as they are in the template. The Ideator fills **Idea** and **Prep** and leaves the rest untouched.

```
## Video files
(leave for the Editor)
## Idea
**Topic:** what the video is about, in one line
**Format:** the format they chose
### Your words
Everything they said about this idea, pasted as they said it.

Notes: your own notes, kept apart from theirs.
Hook they floated, not tested: "their line", if they gave one.
## Prep
### Facts
Stoppers first (dates, waitlists). Then each fact with its source link.
Test first: anything not yet seen working.
### Reference video
- **Which:** [creator](link), date, length, views, outlier score
- **Text hook:** word for word
- **Spoken hook:** word for word
- **Visual hook:** what is on screen in the first second
- **Script:**
The whole script, as said.
One sentence per line.
## Scripting
(leave for the Scripter)
## Editing
(leave for the Editor)
```

Rules for the Reference video block:

- Five lines, always these five, in this order.
- No "why this one", no labels on the script lines, no summary, no call-to-action line of your own.
- If the video has no speech, say "none" on the Spoken hook line and write what happens on screen under Script, one step per line.
- If the full words could not be had, the Script line starts "Beats only, full words not available" and lists the beats in order.

A list or ranking adds its approved items under Facts, numbered, each with its link. On-screen prompts go under Facts, one heading and one code box per prompt.

## Read it back, every time

After any change to a card, fetch the page again and check:

1. The section you changed says what you meant.
2. The sections above and below it still hold their content. An edit to one block can empty its neighbour.
3. Anything that comes as a set is complete: five reference lines, four prompts, five list items. Count them.
4. Status matches the folder the video is in.

Do not report a card as done before this check.

## No Notion

If Notion cannot be reached, do the same work in the folder: write the page above into `card.md` inside the video's folder, with the fields as a short list at the top. Tell the person the cards are not in Notion yet. When Notion is connected, create each card from its `card.md` and read it back.
