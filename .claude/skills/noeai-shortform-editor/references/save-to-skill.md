# "Save this to the skill"

When the person likes an edit or a graphic, they can tell you to keep it, and every later video uses it. That is how their editor gets better over time.

Use this when they say "save this to the skill", "remember this edit", "save this graphic", "add this to my bank", "build a bank of graphics", "always do it like this", "never do that again", in chat or in a pinned note.

**Words used here**
- **Saved rule**: one line they want followed on every video ("no sound effects on cuts").
- **Saved recipe**: one page that says how a whole video was edited, kept under a name.
- **Graphics bank**: their folder of saved graphics, each ready to be made again with new words.

## Where it goes: their folder, never the skill's

Everything is saved in `reference/editing/` in the workspace:

```
reference/editing/
  my-edit-rules.md          saved rules, one line each
  recipes/<name>.md         saved recipes
  graphics/<name>/          one saved graphic: about.md, still.jpg, and the file it is made from
```

**Never write a learned rule, a recipe or a graphic into `.claude/skills/`.** *Why: an update replaces everything in `.claude/skills/` with the newest version, so anything saved there is wiped. `reference/` belongs to the person and an update never touches it.* Make the folders the first time you need them.

## Which of the three is it?

| They liked… | Save it as |
|---|---|
| One habit ("always start on a punch-in", "captions lower", "never use that whoosh") | A rule |
| How a whole video was edited (its pace, framing, overlays, ending) | A recipe |
| One graphic (a card, a name bar, a counter) | A graphic in the bank |

Not sure which: ask one question. "Save this to the skill" right after they pick an option or approve a graphic means the graphic. Right after they approve a whole cut, ask: "The whole edit as a recipe, or one part of it?"

## A rule

Add one line to `reference/editing/my-edit-rules.md` (make the file with the heading `# My edit rules` if it is missing):

`- <the rule, in their words> (saved <date>, from <video folder name>)`

If it contradicts an older line, replace the older line and say so. Never save a rule that breaks a safety rule of the skill (touching the raw, posting, an income promise, a made-up result): say why in one line.

## A recipe

Write `reference/editing/recipes/<name>.md` in the shape of `edit-like-this.md` step 3 (pace, first 3 seconds, framing, overlays, captions, b-roll, sound, ending), from the cut they approved. Leave out anything true of this one video only (its length, its screenshots, its words). Ask for a name if they did not give one. This does not change the house style; that is `edit-like-this.md` step 5.

## A graphic

Run this from the workspace folder. It copies the graphic's source into the bank, makes a picture of it, and writes its `about.md`:

```
python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py save --name <short-name> \
  --source <what it was made from> --file "<the rendered or exported file>" \
  --about "<one line: what it is and when to use it, in their words>" \
  --set <each setting it was made with>
```

- `--source`: for a HyperFrames graphic, the starter's name (`lower-third`) or the folder of the changed copy you rendered. For a ChatCut graphic, the `.jsx` file in the project's `graphics` folder; add `--properties` with a JSON file of its properties list.
- `--file`: the `.webm` or `.mov` you rendered, or for a ChatCut graphic a viewer frame saved as `.jpg` or `.png`.
- `--set`: the look, colours, font and position (`style=2`, `top=1290`…). The words are kept only as an example: a saved graphic is always made again with the words of the video being edited.
- No Python: copy the source into `reference/editing/graphics/<name>/` by hand and write `about.md` with the same lines (one-line description, kind, made from, settings).

**A graphic they saw somewhere else** ("download this and add it to my bank"): study it as `edit-like-this.md` step 2 does, then rebuild the *kind* of graphic with a starter or a changed copy, in their colours and with placeholder words, and save that. Never save the other creator's file, logo, words or numbers.

## What you say

One line, every time, with what and where:

> Saved: your name bar (look 2, orange tag) is in `reference/editing/graphics/my-name-bar/`. I'll use it whenever a video needs a name bar.

> Saved to `reference/editing/my-edit-rules.md`: "no sound effects on cuts". I'll follow it on every video from now on.

They can read, change or delete anything in `reference/editing/` themselves. If they say "forget that rule" or "remove that graphic", delete the line or the folder and say so in one line.

## How it gets used

SKILL.md, "Before every edit: read what they have saved". Rules are applied without asking. A saved graphic that fits is used before a starter (the skill `noeai-motion-graphics` reads the same bank). When you use a saved thing, say so in the storyboard ("your saved name bar at 0:02"), so they can say no.
