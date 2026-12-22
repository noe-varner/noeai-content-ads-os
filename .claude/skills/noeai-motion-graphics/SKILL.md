---
name: noeai-motion-graphics
description: "Makes an animated graphic that sits over a video (a card that pops in with a title and a line, a number that counts up, a numbered list item, a lower third: a name bar near the bottom) and places it on the video's timeline in ChatCut. Two ways - ChatCut's own built-in graphics (the default, nothing to install) and HyperFrames (richer, with sound, needs three free programs). Use when the Editor's storyboard calls for a graphic, or the person says \"add a graphic\", \"make a card that says…\", \"add a counter\", \"put the list on screen\", \"animate this\", \"add a lower third\", \"put my name on screen\", \"give me three options\", \"save this graphic\", \"do you have HyperFrames?\"."
---

# Motion graphics

You add one animated graphic at a time over a video the Editor is cutting. The person is a coach or business owner, not a designer. Speak plainly, define any word the first time you use it, and say why you do each step.

A person who only wants a plain cut never sees this skill. Don't offer graphics nobody asked for, and never mention installing anything unless they ask for a HyperFrames graphic or ask whether you have HyperFrames.

**Words used in this skill**
- **Motion graphic**: a picture or text that moves on screen, such as a card that pops in.
- **Overlay**: anything placed on top of the video.
- **Timeline**: the edit inside ChatCut: clips laid out in order on tracks.
- **Track**: one layer of the timeline. V1 is the camera; graphics sit on a track above it.
- **See-through background**: the graphic has nothing behind it, so the video shows through around it.
- **Safe area**: the part of a 1080 × 1920 vertical video that Instagram and TikTok don't cover with their own buttons and text: from 150 to 930 across, and from 220 to 1500 down.
- **HyperFrames**: a free, open tool (by HeyGen, not ours) that turns a small web page into a video.
- **Lower third**: a bar near the bottom of the frame with the person's name and one line under it (what they do). Shown once, near the start.
- **Look**: one of three ready-made versions of the same graphic: the same words and colours, a different layout and movement. The `style` setting picks it (1, 2 or 3).
- **Graphics bank**: the person's own folder of graphics they told you to save, `reference/editing/graphics/`.

## The two ways

| | ChatCut's built-in graphics | HyperFrames |
|---|---|---|
| When | **The default.** Every graphic, unless the person asks for HyperFrames | Only when the person asks for it, or asks for something the built-in ones can't do |
| Needs | ChatCut, which the Editor already uses. Nothing to install | Three free programs on the computer: Node, Google Chrome and FFmpeg |
| You get | A graphic that lives inside ChatCut, where its words and colours can still be changed | A small video file with a see-through background and its own sound, placed on the timeline |
| How | `references/chatcut-graphics.md` and the files in `chatcut/` | `references/hyperframes.md`, the starters in `hyperframes/`, and `scripts/graphics.py` |

*Why two: most people should never have to install anything to get a card on screen. HyperFrames is there for the people who want more and are happy to set it up once.*

## The rules every graphic follows

1. **Nothing made up, and no income claims.** No invented result, number, name, quote or review, and nothing that promises the viewer money or any guaranteed outcome. *Why: a graphic is read as proof. A made-up one is a lie on screen, and an income promise can get the account restricted.*
2. **Every number comes from the person.** A counter counts to a figure they gave you, in their words ("emails answered this month"). If they have not given one, ask; never fill one in. If you are not sure the number is real, ask where it comes from.
3. **Large enough for a phone.** No text smaller than 40 px on the 1080 × 1920 frame. A title is 60 px or more. A few words, not a sentence. *Why: the video is watched on a phone held at arm's length.*
4. **Inside the safe area.** Nothing that must be read goes outside 150–930 across and 220–1500 down. Never over the person's eyes or their captions: use the two image boxes saved under **Editing style** in `reference/config.md`.
5. **Their colours and their font, from `reference/config.md`.** Never a colour written into this skill. The greys inside the starter files are placeholders.
6. **Storyboard first.** The Editor lists the graphics (the word each lands on, what it says) and gets a yes before you build any. *Why: a list costs a minute; a built graphic costs much longer, and most get cut.*
7. **One graphic at a time, on its word.** It appears on the word that says it and leaves before the next idea starts.
8. **Never install anything without a yes.** Not a program, not a tool through `npx`, not a skill.
9. **Nothing is posted, exported to an outside service, or paid for from here.** ChatCut can also generate images and video for credits; this skill never uses that.

## The steps

**Step 1. Know what to make.** From the Editor's approved storyboard, or from the person: what it says, which word it lands on, how long it stays. If any words or numbers are missing, ask for them. Do not write them yourself.

**Step 2. Get their colours and font (once).** Read `reference/config.md`:
- Colours: the **Graphic colours** line under `## Editing style` (background, accent, text on the accent). If that heading is not there yet, the **Brand colours** line under `## Ad creative`.
- Font: the **Graphic font** line under `## Editing style`. If it is not there, the **Type feel** line under `## Ad creative` tells you what to suggest.

If they are blank, ask once, one question at a time, and save the answers:

> "What colours should your graphics use? I need three: a background colour for the card, one accent colour, and the text colour. Colour codes like #1A1A1A are best. If you don't have brand colours, say so and I'll suggest a dark card, white text and one accent for you to pick."

> "And which font? If you're not sure, I'll use Inter, a clean one that reads well on a phone."

Write them to `reference/config.md` under `## Editing style` as `- Graphic colours: background ___, accent ___, text on the accent ___` and `- Graphic font: ___` (add the heading at the end of the file if it is missing). Never ask again once they are saved.

**Step 2b. Look in their bank first.** List `reference/editing/graphics/` (if it is there) and read each folder's `about.md`: one line on what the graphic is and when to use it. **If a saved graphic fits what is being asked for, use it, not a starter:** same layout and settings, the new video's words. An `index.html` inside means HyperFrames (`graphics.py render reference/editing/graphics/<name> …`); a `.jsx` means ChatCut's built-in graphics (add that file as `references/chatcut-graphics.md` step 2 says). Say you are using it ("your saved name bar"), so they can say no. *Why: they saved it because they liked it. Starting from a starter again throws that away.*

**Step 3. Pick the way.**
- They did not ask for HyperFrames: use the built-in graphics. Go to `references/chatcut-graphics.md` and follow it. Stop reading here.
- They asked for HyperFrames, or for something the built-in graphics can't do (say which, and offer HyperFrames in one line): go to step 4.

**Step 4. The first HyperFrames graphic: check the computer.** Run the check. It only looks; it installs nothing.

`python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py check`

(No Python? Run `node --version` and `ffmpeg -version`, and look for Google Chrome in Applications.)

Tell them the result in plain words, one line each:

> "HyperFrames needs three free programs on this computer. Here is what I found:
> - **Node** (runs the HyperFrames tool): yes / not here. Get it from https://nodejs.org/en/download
> - **Google Chrome** (the browser; HyperFrames opens it out of sight to draw each frame): yes / not here. Get it from https://www.google.com/chrome/
> - **FFmpeg** (turns the drawn frames and the sound into a video file): yes / not here. Get it from https://ffmpeg.org/download.html"

Then:

- **All three are there.** Ask before the first render, once:
  > "All three are here. The first time, I need to download the HyperFrames tool itself, about 110 MB, free, from its makers. It stays in a cache on your computer and nothing else changes. OK to go ahead?"

  A yes: write `- HyperFrames: yes` under `## Editing style` in `reference/config.md` so you never ask again, and go to step 5. A no: say "No problem, I'll make it with ChatCut's built-in graphics instead" and go to `references/chatcut-graphics.md`.
- **Any one is missing.** Say which, give its link, and say:
  > "You can install it and tell me when it's done, or I can make this graphic with ChatCut's built-in graphics right now, with nothing to install. Which would you like?"

  Do not install it for them unless they ask you to, and then only that one program. If they pick the built-in graphics, or don't answer the install question, use `references/chatcut-graphics.md` and don't bring it up again in this video.

On later graphics, if `reference/config.md` says `HyperFrames: yes`, skip this step.

**Step 5. Make and place the HyperFrames graphic.** Follow `references/hyperframes.md`: pick the starter, render it with the person's words, colours and font into the video's `graphics/` folder (`content/shortform/5-editing/<video>/graphics/`), then place it on the track above the camera in ChatCut.

**A video being edited inside Edits** (the Editor's `edit-in-edits.md` path) has no ChatCut, so the built-in graphics are not available: HyperFrames is the only way there. Render with `--format mov` and place it with `references/hyperframes.md`, "Put it on the video in Edits". A `.webm` file does not work in Edits.

If the render fails, read the last lines it printed, try once more, and if it fails again say so in one line and make the graphic with the built-in graphics instead. *Why: the person asked for a graphic, not for a tool.*

**Step 6. Check before they see it.** Whichever way you used: `preview_timeline` with viewer frames before, during and after the graphic. Look for: the video showing around the graphic, the text readable and inside the safe area, eyes and captions clear, the graphic on its word. Fix what you find, then hand back to the Editor's review step. One version until it is approved.

## Three options

When the person asks for options ("give me three options", "show me a few versions", in chat or in a note pinned on the review page), make three **clearly different** versions of that ONE graphic and let them pick. *Why: choosing between three takes them ten seconds; describing what they want from nothing takes much longer.*

**The same in all three:** their words, their numbers, their colours, their font, the word it lands on. **Different in each:** the layout, how it arrives, and what stands out. Three sizes of the same card are not three options.

1. **Start from the bank.** A saved graphic that fits is option 1; make the other two different from it.
2. **HyperFrames** (they asked for it and the check says ready): one command renders looks 1, 2 and 3 and a side-by-side picture, into the video's `graphics/options/` folder:

   `python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py options <starter> --out "<the video's folder>/graphics/options" --set … (every setting except style)`

   It writes `option-1.webm`, `option-2.webm`, `option-3.webm` and `options.jpg`. All four starters have three looks.
3. **ChatCut's built-in graphics** (the default): `pop-card.jsx`, `counter.jsx`, `list-rows.jsx` and `lower-third.jsx` have a `style` property. Add the template once, then for each look place it with `propertyOverrides` `"style": "1"`, then `"2"`, then `"3"`, and capture it as the Editor's `references/review-page.md` section 3b says. Take each one off the timeline after capturing it.
4. **A graphic with no looks** (the rating row, the follow card, the backdrop, or something custom): make three by hand. Copy the file three times and change the layout or the movement in each copy; never the words or colours. Say it will take longer.
5. **Show all three, numbered 1 to 3,** the way the Editor's skill says ("Three options of one graphic"): on the review page when there is one, otherwise the three files and `options.jpg` with its full path.
6. **Place only the one they pick.** Leave the others in `graphics/options/`. Never choose for them, and never place two.

Every rule above still holds for every option: nothing made up, their numbers only, phone-sized, inside the safe area.

## Do you have HyperFrames?

When the person asks whether you have HyperFrames, can use it, or whether it is set up: run `python3 .claude/skills/noeai-motion-graphics/scripts/graphics.py check` and answer from its `ANSWER:` line, in one line, yes or no, with what is missing. It looks for Node, Google Chrome, FFmpeg, and whether the HyperFrames tool itself has been downloaded to this computer yet. **Never answer from memory or from `HyperFrames: yes` in the config:** a program can be removed after that line was written. If something is missing, offer to install it or to use the built-in graphics, and install only after a yes (step 4). The exact words are in the Editor's skill, "Do you have HyperFrames?".

## Saving a graphic they like

"Save this graphic", "save this to the skill", "add it to my bank": the Editor's `references/save-to-skill.md`. It goes in the person's own `reference/editing/graphics/`, with `graphics.py save`. **Never save anything into this skill's folders:** an update replaces them.

## What a first graphic looks like, start to finish

The person types: **"Add a card that says 'Three calls a week' when I talk about my calendar."**

1. Colours and font are saved: no questions. (Not saved: the two questions in step 2.)
2. You ask only what is missing: "What should the line under the title say, or should it be the title alone?"
3. You build it with ChatCut's built-in graphics, place it on the word "calendar", check the frames, and say: "The card is on at 0:14 for three seconds, in your colours. Have a look in ChatCut."

If instead they type **"Make it with HyperFrames"** or **"I want the fancier one with the sound"**, they see step 4's three lines and the one question, then the same hand-back.

## Files

- `references/chatcut-graphics.md` and `chatcut/`: the built-in way (the default).
- `references/hyperframes.md`: the HyperFrames way, with what was tested and what was not.
- `hyperframes/pop-card/`, `hyperframes/counter/`, `hyperframes/list-item/`, `hyperframes/lower-third/`: the four starters. Each has its settings at the top of its `index.html`, three looks, and one sound made for this skill.
- `scripts/graphics.py`: `check` (is HyperFrames ready), `render` (one graphic), `options` (the three looks and a side-by-side picture), `sheet` (the picture alone), `save` (into the person's bank). Plain Python 3, nothing else to install. Optional: `references/hyperframes.md` gives the same render by hand.
- `reference/editing/graphics/` in the workspace (not in this skill): the person's bank of saved graphics. Read it in step 2b.
