# Graphics built inside ChatCut (the default path, nothing to install)

ChatCut can draw animated graphics itself. This skill ships seven ready-made ones in `chatcut/`. You fill in the person's words and colours, add the graphic to their project, and place it over the video on the word it belongs to. It needs ChatCut Desktop and nothing else, so use this path unless the person asked for something these seven cannot do.

**Words used here**
- **Motion graphic**: a small animated graphic (a card, a counter, a list) drawn by code, laid over the video.
- **Template**: one of the ready-made graphic files in `chatcut/`.
- **Property**: one thing about a graphic you can change without touching its code: a line of text, a colour, a time.
- **Frame**: one still picture of the video. Read the project's frames per second with `manage_timelines` action `list`; at 30, one second is 30 frames.
- **Safe area**: the part of the screen Instagram does not cover with its own buttons and text.

## The seven templates

| File | What it shows | Canvas (wide x tall) | Where it goes |
|---|---|---|---|
| `pop-card.jsx` | A card with a title and one line under it | 800 x 240 | Top box |
| `counter.jsx` | A number counting up on a card, with a label | 700 x 300 | Chest box |
| `list-rows.jsx` | Up to three numbered rows, each arriving on its own moment | 600 x 400 | Chest box |
| `rating-row.jsx` | Three cards side by side, each with a verdict stamped under it | 800 x 320 | Top of the frame (it is taller than the top box: see "Place it") |
| `follow-card.jsx` | Their handle and a Follow button that gets tapped | 800 x 240 | Top box |
| `lower-third.jsx` | Their name with one line under it (what they do), in a bar. Once, near the start | 800 x 220 | Near the bottom, inside the safe area (see "Place it") |
| `backdrop.jsx` | A plain full-screen background, with optional dots | 1080 x 1920 | A track under the other graphics |

Each file starts with three short blocks: **THE LOOK** (colours and font), **THE WORDS** and **TIMING**. Those are the only parts that change. `chatcut/properties.json` holds, for each template, its canvas size and the exact `properties` list ChatCut needs.

**Three looks.** `pop-card.jsx`, `counter.jsx`, `list-rows.jsx` and `lower-third.jsx` have a `style` property: `"1"`, `"2"` or `"3"`. Each is the same words and colours with a different layout and movement (the top of each file says what the three are). Use look 1 unless the person picked another. The looks are how three options of one graphic are made (SKILL.md, "Three options").

**Their saved graphics come first.** If `reference/editing/graphics/` holds a saved graphic that fits (SKILL.md step 2b), use its `.jsx` and its saved settings in place of a template here.

## The rules

1. **Nothing made up goes on screen.** No invented result, no income claim, no promise of what the viewer will get. *Why: a number in a graphic reads as a fact about the person.*
2. **Every number comes from the person.** It is on their card, in their raw, or they told you. If you do not have it, ask; never fill in a likely one. The counter's default is 0 for this reason.
3. **Every word is theirs,** from the card's script or their own notes, in the voice of `reference/voice.md`. The placeholder text in the templates ("Your title") never ships.
4. **Big enough for a phone.** On the finished 1080 x 1920 frame, no text under 30 pixels tall. If their words do not fit, use fewer words; do not shrink the text. *Why: most people watch on a phone held at arm's length.*
5. **Inside the safe area:** x 150 to 930, y 220 to 1500 on a 1080 x 1920 frame. Instagram covers the rest.
6. **Never over the eyes or the captions.** Graphics go in the two image boxes saved in `## Editing style` in `reference/config.md` (top box and chest box). While the text hook is up, use the chest box.
7. **A list first, then build.** Write the graphics as a list (the word each lands on, what it shows) and get a yes before making any (the editor skill's storyboard rule).
8. **No paid generation.** These graphics use none. ChatCut's generated video, images, voices and music cost credits and are never used without the price and a yes for that one job.

## Step 1. Get their colours and font (once)

Read `reference/config.md`:
1. `## Editing style`, the line `Graphic colours` (background, accent, text on the accent). Use it if it is filled in.
2. If it is blank, `## Ad creative`, the line `Brand colours`.
3. If both are blank, ask once: **"What are your brand colours? Give me a background colour, one accent colour, and whether text on the accent should be white or dark. If you do not have any, I will use a dark card with white text."** Save the answer on the `Graphic colours` line so no agent asks again.

No answer, or "none": use the fallback already in every template, a near-black card with white text and a white accent.

How the three colours map to the properties:

| Their colour | Property |
|---|---|
| Background | `cardColor` (and `colorTop`, `colorBottom` in the backdrop) |
| Accent | `accentColor` |
| Text on the accent | `onAccentColor` |
| Text on the card | `textColor`: white on a dark card, near-black on a light one |
| Second line | `mutedColor`: a little softer than `textColor` |

**Font.** The font must be one ChatCut can load, or the export may swap it for another. If they name a font, look it up with `search_fonts` and use the family name exactly as it comes back. If it is not there, say so and offer the closest one that is. With no preference, use the template's plain default. Save the choice on the `Graphic font` line under `## Editing style`.

## Step 2. Add a template to their project

1. Find the project's own working folder: `read_project` returns it as `projectHome.workspacePath`. Copy the template file into a `graphics` folder inside it. *Why copy: ChatCut keeps reading the file you gave it, so the file has to live with the project, and the shipped template stays untouched for the next video.*
2. Open `chatcut/properties.json` and take that template's entry. Replace the colour and font `defaultValue`s with the person's from step 1.
3. `push_asset` with:
   - `filePath`: the full path of the copy
   - `type`: `motion-graphic`
   - `motionGraphicAuthoring`: `existing` (it is a finished graphic, not a new design)
   - `width` and `height`: from the entry
   - `duration`: its length in microseconds (3 seconds is 3000000). Use the longest time it will be on screen
   - `properties`: the list from the entry
   - `name`: a plain name the person will recognise
4. Keep the `assetId` it returns. If it answers with a validation error, the property list and the file disagree: use the list from `properties.json` unchanged except for the default values.

One template is added once per project. Each time you place it you can give it different words.

## Step 3. Place it

`edit_item` with one entry in `adds`:

```
{ "type": "motion-graphic", "assetId": "<from step 2>", "trackId": "V2",
  "startFrame": <frame>, "durationFrames": <frames on screen>,
  "left": <x>, "top": <y>, "width": <width>,
  "propertyOverrides": { "title": "<their words>", "line": "<their words>" } }
```

- **Track:** V1 is the camera. Graphics go on V2 and up. Two graphics on screen at once go on two different tracks. The backdrop goes on the lowest of them.
- **Position:** `left` and `top` are the graphic's top-left corner on the 1080 x 1920 frame. Pass `width` only; the height follows. Every template except the backdrop has empty room round its card for the pop, so the card sits a little inside the numbers you give.
- **Size:** at its own canvas width the text is already phone-sized. Making it narrower shrinks the text by the same amount, so check rule 4 before you scale down.
- **`propertyOverrides`** changes the words, colours and times for this one placement. When you update it, send every value you want, not only the one that changed, so nothing depends on what was sent before.
- **Length:** the graphic fades out over its last fifth of a second, wherever you end it.

Starting points that fit the usual boxes (top box x 160 to 920, y 220 to 420; chest box x 285 to 795, y 1150 to 1490). Read their own boxes from `## Editing style` and adjust.

| Template | left | top | width | What to know |
|---|---|---|---|---|
| `pop-card.jsx` | 140 | 200 | 800 | The card lands at y 230 to 410 |
| `follow-card.jsx` | 140 | 195 | 800 | Keep the line under the handle to about 18 letters |
| `counter.jsx` | 252 | 1160 | 576 | Scaled to fit the chest box |
| `list-rows.jsx` | 257 | 1140 | 566 | Three short rows. More than three items: place it again for the next three, with `startNumber` 4 |
| `lower-third.jsx` | 140 | 1270 | 800 | The bar lands at about y 1300 to 1460, the bottom of the safe area. If their captions sit there, put it in the chest box above them, or show it before the captions start. Their name and their line are theirs: never a title they did not give you |
| `rating-row.jsx` | 140 | 210 | 800 | Reaches down to about y 490, below the top box. Use it only when their eyes sit lower than that and no text hook is on screen |
| `backdrop.jsx` | 0 | 0 | 1080 | Full screen |

## Step 4. Time it to the spoken word

A graphic arrives on the first sound of the word it shows. *Why: a card that lands half a second late looks like a mistake.*

1. Find the word on the **cut** timeline, not in the raw: `preview_timeline` with `views:["transcript"]` over that stretch, or `find_transcript` with the word. Never guess a time.
2. `startFrame` = the frame of that word.
3. Times inside a graphic are **seconds counted from the graphic's own start**, not from the start of the video. For a list, `beat2` is how long after row one's word row two's word is said: (frame of word two minus `startFrame`) divided by the frames per second. The same goes for `countAt` (when the number starts counting), `tapAt` (when they say "follow") and the rating row's `beat` and `vbeat` times.
4. End it where the next graphic starts, or when they move to the next point.
5. If a later edit moves the clips underneath (a ripple edit), the graphics above may not move with them. List the tracks again with `preview_timeline` and check each graphic still sits on its word.

## Step 5. Sound (free, built in)

ChatCut has a library of short sound effects that costs nothing and needs no generation. A soft sound as a card arrives makes it feel finished.

1. `browse_library` with `category` `sound-effects` and a `query` such as "whoosh", "pop" or "click". Pick a short, soft one.
2. `edit_item` adds `{ "type": "audio", "assetId": "library:sound:<id>", "startFrame": <the graphic's startFrame> }`. With no `trackId` ChatCut puts it on a new audio track of its own, which is what you want: it plays over the voice, not instead of it.
3. Keep it well under the voice (lower it with `volume` on the item if it stands out), and do not put one on every graphic in a fast run of cards: one sound per group is enough.

Use the same sound through one video. Never use ChatCut's sound or music **generation** for this: that costs credits. If the library cannot be reached, leave the graphics silent and say so.

These sounds stay in the no-music file the Editor saves for ads. Before a video runs as a paid ad, the person should check ChatCut's terms for its sound library, or ask for a copy without them.

## Step 6. Look before they do

`preview_timeline` with `views:["viewer"]` and `viewerFrames` set to four frames for each graphic: just after it arrives, once it has settled, at its busiest moment (the number mid-count, the button tapped), and just before it leaves. Add `viewerCrop` (x, y, width, height on the frame) for a close-up of small text.

Check, on the real footage behind it:
- the words are theirs, spelled right, and none are cut off
- every number is the one they gave you
- the text is readable at phone size, and stands out from the picture behind it
- it sits inside its box: not on the eyes, not on the captions, not outside the safe area
- it arrives on the word

Fix what you find before showing anyone.

## Changing a graphic later

- **Different words, colours or timing:** `edit_item` updates with the item's `id` and the full `propertyOverrides`.
- **A different shape:** edit the copy in the project's `graphics` folder (never the shipped template). ChatCut reads the file again and every placement of it changes. Then look at the frames again.

## What these seven do not do

No charts, no maps, no animated diagrams, no kinetic lettering, nothing that draws a person or a product. For those, use this skill's other path, or say plainly that it is outside what the built-in graphics can do. Do not stretch a template into something it was not made for.
