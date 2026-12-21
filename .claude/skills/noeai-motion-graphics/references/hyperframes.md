# The HyperFrames path

Read this only after the person has asked for a HyperFrames graphic and the check in `SKILL.md` came back ready. Everything here was tested on a Mac in December 2026 with HyperFrames 0.10.59 and ChatCut Desktop. What was not tested is listed at the end; treat those as unknown, not as true.

**Words used here**
- **HyperFrames**: a free, open tool from HeyGen that turns a small web page into a video, frame by frame. It is not ours. Its site: https://hyperframes.heygen.com
- **Render**: to turn the page into a video file.
- **See-through background**: the video has nothing behind the graphic, so the person's video shows through everywhere the graphic isn't. Editors call this an alpha channel.
- **Starter**: one of the four small pages in `hyperframes/` that you fill in and render.
- **Look**: one of three versions of the same starter (the `style` setting, 1, 2 or 3): same words and colours, different layout and movement.
- **npx**: a helper that comes with Node. It downloads a tool the first time and runs it.

## 1. The four starters

Each is one folder in `hyperframes/` with one page (`index.html`) and one sound. All are 1080 × 1920, see-through, and sit inside the safe area (150 px clear on each side).

| Starter | What it is | Its settings | Length | Sound |
|---|---|---|---|---|
| `pop-card` | A card with a title and one line. Pops in, holds, fades out | `title`, `line`, `bg`, `accent`, `ink`, `top`, `font` | 3 s | A soft pop as it lands |
| `counter` | A number that counts up (or down) to a final number, with a label | `from`, `to`, `before`, `after`, `label`, `bg`, `accent`, `ink`, `top`, `font` | 3 s (the count ends at 1.5 s) | A pop as the number lands |
| `list-item` | A numbered item that slides in from the left. Render once per item | `number`, `text`, `bg`, `accent`, `onaccent`, `ink`, `top`, `font` | 2.5 s | A soft whoosh as it slides |
| `lower-third` | Their name with one line under it (what they do), in a bar near the bottom. Once, near the start | `name`, `title`, `bg`, `accent`, `onaccent`, `ink`, `top`, `font` | 3.5 s | A soft whoosh as it arrives |

Every starter also takes `style`: `1`, `2` or `3`, three looks of the same graphic (the top of each `index.html` and its styles say what each look is). Leave it out for look 1.

- `bg` is the card's colour, `accent` the highlight, `ink` the text, `onaccent` the number on the badge. They come from `reference/config.md`. The greys inside the starters are placeholders, never the answer.
- `top` is how far down the frame the graphic starts, in pixels. Use one of the person's two image boxes from `reference/config.md` (Editing style). *Why: those boxes are the two places that never cover their eyes or their captions.* The lower third defaults to `top` 1290, the bottom of the safe area; if their captions sit there, use the chest box or show it before the captions start. The card and the counter are about 300 px tall, so they go in the chest box; a list item (about 150 px for one line of text) fits either box. With no saved boxes, leave `top` out: the starters default to just under where captions usually sit.
- `font` must be a family HyperFrames ships with. Inter, Montserrat and Oswald were tested; its own list also names Poppins, Roboto, Lato, Open Sans, Nunito, Outfit and Playfair Display. If their font is not one of these, pick the closest and tell them which. After the first render with a new font, look at a frame to confirm it is that font. *Why: a name HyperFrames can't load silently falls back to a plain font. This was seen in testing.*
- `before` and `after` go around the counter's number (a currency sign, "%", " hrs"). Decimals are kept as typed: `to=4.5` counts in tenths.
- The three sounds were made from scratch with FFmpeg for this skill (a sine sweep and filtered noise), so there is nobody to credit and nothing to license.

## 2. Render one

Run the script from the workspace folder. It copies the starter to a temporary folder, fills in the settings, renders, and checks the result. It never changes the starter.

```
python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py render pop-card \
  --out "content/shortform/5-editing/<video>/graphics" --name card-1 \
  --set title="<their words>" --set line="<their words>" \
  --set bg=<their background> --set accent=<their accent> --set ink=<their text colour> \
  --set font=<their font> --set top=<top of the image box>
```

- Add `--seconds 4` to change how long it stays up (1.5 to 10). The fade-out moves with it.
- It prints three lines: `FILE`, `SEE-THROUGH BACKGROUND: yes`, `SOUND: yes`. If either says NO, do not place the file; it would cover the video or play silent.
- It saves a `.webm` file. *Why: in testing a 3-second card was about 125 KB as `.webm` and about 12,000 to 18,000 KB as `.mov`, and ChatCut showed both correctly.* Add `--format mov` only if a thin coloured edge looks soft.
- A render takes about 15 seconds. The very first one also downloads HyperFrames itself (about 110 MB), which is why the person says yes first.
- The script uses the person's own Google Chrome. *Why: left alone, HyperFrames downloads a second copy of Chrome (about 600 MB).*
- It needs the internet while it renders. *Why: the starters load their animation library (GSAP, free to use) from the web, as every HyperFrames project does.*
- It turns off HyperFrames' usage notes to its makers, and never installs anything into the person's AI app.

**Three options of one graphic.** One command renders looks 1, 2 and 3 and a numbered side-by-side picture:

```
python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py options lower-third \
  --out "content/shortform/5-editing/<video>/graphics/options" \
  --set name="<their name>" --set title="<their words>" --set bg=<…> --set accent=<…> --set onaccent=<…> --set ink=<…> --set font=<…>
```

It writes `option-1.webm`, `option-2.webm`, `option-3.webm` and `options.jpg` (about 30 seconds each look). Do not pass `style`. Showing them and taking the pick: SKILL.md, "Three options". `graphics.py sheet --out <folder> a b c` makes the picture alone from any two to five clips or stills.

**A saved graphic, or a copy you changed.** `render` and `options` take a folder in place of a starter's name: `graphics.py render reference/editing/graphics/<name> --out … --set …`. The folder needs an `index.html` built like the starters.

**Save one to the person's bank.** `graphics.py save` (the Editor's `references/save-to-skill.md`). It writes to `reference/editing/graphics/`, never into this skill.

**No Python?** The same render by hand, from inside a copy of the starter's folder:

```
npx --yes hyperframes@0.10.59 render . --format webm \
  --variables '{"title":"...","line":"...","bg":"#...","accent":"#...","ink":"#..."}' \
  --output "<the video's folder>/graphics/card-1.webm"
```

By hand, the font is the one line marked `FONT` in the page's styles, and the length is the two `data-duration` numbers. Change them in the copy.

## 3. Put it on the video in ChatCut

These are the same ChatCut tools the Editor uses. Pass the video's `projectId` on every call.

1. **Bring the file in.** `push_asset` with `filePath` = the full path of the rendered file and `skipTranscription: true`. *Why: a graphic has no speech, and skipping it means nothing is uploaded.* Keep the `assetId`.
2. **Make sure there is a track above the camera.** `edit_track` action `list`. If V1 is the only video track, `edit_track` action `create`, `type` video, `name` Graphics. *Why: a higher track is drawn on top.*
3. **Place it.** `edit_item` with one entry in `adds`: `type` video, the `assetId`, `trackId` V2 (or the Graphics track), `startFrame` = the frame of the word it lands on, `durationFrames` = its length in seconds × the timeline's frame rate, `sourceIn` 0, `left` 0, `top` 0, `width` 1080. The graphic's sound arrives with it on an audio track of its own. ChatCut will warn that this sound overlaps the voice: that is what you want, so leave both playing.
4. **Check it.** `preview_timeline` with `views: ["timeline","viewer","sound"]` and three `viewerFrames`: one before the graphic, one in the middle, one after. You must see the person's video around the graphic in the middle frame, the same video with no graphic before and after, and a short stretch of sound on the graphic's audio track right where it starts. If the middle frame is black or a flat colour everywhere except the graphic, the background did not come through: remove it and say so.

Keep the rendered file in the video's `graphics/` folder for as long as the project is in use. *Why: ChatCut points at the file where it is; it showed the original path back, not a copy. Whether a moved file still plays was not tested.*

## 3b. Put it on the video in Edits

Only when the Editor is doing the whole edit inside Instagram's Edits app (`noeai-shortform-editor`, `references/edit-in-edits.md`). These are Edits' own tools.

1. **Render a `.mov`:** add `--format mov` to the render in section 2. *Why: Edits took the `.webm` into its media list but could not read it (no length, no picture) and refused to place it. The `.mov` is bigger, about 12,000 KB for 3 seconds.*
2. **Place it:** `addOverlay` with `path` = the full path of the `.mov`, `startSeconds` = the second of the word it lands on, `x` 0.5, `y` 0.5, `scale` 1. It lands on its own layer above the video, full frame, for its own length. The file must be in a folder inside the person's home folder; Edits refuses a temporary folder.
3. **Check it:** `frameSheet` with `id` `""`, `path` `""`, `times` = one second before, one in the middle, one after, `columns` 3, `cellWidth` 270. You must see the person's video all around the graphic in the middle frame. If it is black or a flat colour around the graphic, remove it and say so.
4. Its sound comes with it, at full volume; lower it with `setVolume` on the graphic if it is louder than their voice.

A graphic placed this way slides along with the video when a cut before it is made longer or shorter.

## 4. Something the four starters can't do

If the person wants a graphic that is none of the three (a chart, a comparison, their own layout), two honest choices:

1. **ChatCut's built-in graphics** (`references/chatcut-graphics.md`). Try this first.
2. **HyperFrames' own skills.** HyperFrames publishes official skills that teach an AI to build any graphic with it. They belong to HyperFrames (free, open, Apache 2.0 licence) and are not copied into this workspace. The person installs them once, themselves, by typing this in the Terminal app:

   `npx skills add heygen-com/hyperframes`

   and choosing "Core Skills". Then they can ask for the graphic in plain words and the HyperFrames skill does the building. Ask it for 1080 × 1920, a see-through background, and a `.webm` file, then place the file with section 3 above. Never run that install for them without a yes.

## 5. What was tested, and what was not

**Tested and working**
- All three original starters render with a see-through background and their sound, as `.webm` (VP9 video, Opus sound) and as `.mov` (ProRes 4444 video, AAC sound).
- The `lower-third` starter and the three looks of all four starters render as `.webm` with a see-through background and sound (`graphics.py options`), and the side-by-side picture is made. Saving to a bank folder and rendering again from that folder.
- In ChatCut, both kinds sit on a track above a plain colour clip with that clip showing through everywhere around the graphic, and the graphic's sound plays on its own audio track. Checked in the viewer frames, in the sound readout, and in a finished H.264 `.mp4` export.
- Rendering with the person's own Google Chrome.
- The script's check, its settings, `--seconds`, and the font swap.

- In Edits (Instagram's editing app, Mac), the pop-card as a `.mov` placed with `addOverlay` over a video: the video showed through all around the card in the app's own frames and in a finished 1080 × 1920 export, and the card's sound was in the export.

**Tested and NOT working**
- A `.webm` graphic in Edits. It could not be read or placed. Use `.mov` there.
- Giving ChatCut a HyperFrames page directly as one of its own motion graphics. ChatCut refused it ("HTML entry must contain one `<script type="module">`"). The two tools use different page formats. Always render to a video file first.

**Not tested: do not promise these**
- Windows, and any Mac without Apple silicon.
- A computer that has never run HyperFrames before (the first download was already on the test computer).
- A PNG image sequence in ChatCut.
- The `lower-third` starter and looks 2 and 3 of any starter as `.mov`, and placed in ChatCut or Edits (they render the same kind of file as look 1).
- The "has the HyperFrames tool been downloaded" check on Windows, or when it was installed some way other than through `npx`.
- The counter and the list item in Edits (only the pop-card was placed there; all three render the same kind of `.mov`).
- Rendering with no internet.
- Moving or renaming the rendered file after it is placed.
- Graphics made with the official HyperFrames skills (section 4, choice 2) placed in ChatCut. The file kinds are the same, so it should behave the same, but it was not done.
- A HyperFrames version newer than 0.10.59.
