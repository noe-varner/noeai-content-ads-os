# Making the picture

A **prompt** is the written description you send to an image model. The model draws what the prompt says, so a vague prompt gets a generic picture. This file is how to write one that comes back usable, how to put the person's real face on it, and how to check the result.

## 1. Decide the shape

| Shape | Written as | Where it shows |
|---|---|---|
| Tall | `4:5` | The Facebook and Instagram feed. The default |
| Square | `1:1` | Feed, and it also works in most other places |
| Full screen | `9:16` | Stories and Reels |

Use `4:5` unless the person asks for another. One shape per batch.

## 2. Write the prompt

Write one dense prompt per ad. Start with a short constraints block, then describe the picture from top to bottom.

```
CONSTRAINTS
- A <shape> advertisement image.
- Render ONLY what is described below. Do not add any other text, logo, watermark, badge, icon or button.
- Every piece of text is quoted below. Render it exactly, letter for letter, no extra words, no misspellings.

BACKGROUND: <colour in plain words plus the colour code if the person has one>, <flat / soft gradient / a real setting>.
TOP (upper third): <what is there>. Text reading EXACTLY: "<hook line>", <size: the largest text in the picture>, <colour>, <style: bold clean sans-serif / elegant serif>, <left / centre>.
MIDDLE: <the person, the product or the picture: who, framing, which side, how much of the frame>.
BOTTOM (lower fifth): <supporting line or button-style line>, text reading EXACTLY: "<words>".
LIGHTING AND FEEL: <soft daylight / studio / warm>, <photographic / flat graphic>.
<shape> image.
```

What makes it work:

- **Quote every word that appears.** Models misspell text they are left to invent.
- **Forbid extras.** Without that line, models add made-up logos and small nonsense text.
- **Say where each thing sits**, in thirds or fifths of the frame.
- **Name the shape at the start and again at the end.**
- **For a symbol, name the symbol** ("a small tick mark", "a right-pointing arrow"). Never write the word alone as if it were text, or the model prints the word.
- **Brand look** comes from "Ad creative" in `reference/config.md`: the person's colours, the feel of their type, their logo. If those lines are empty, ask once and save them. Models only come close to a named font; say "a bold clean sans-serif", not a font's name.
- **A logo is never generated.** Leave a clear empty corner for it and tell the person where it goes, or place their real logo file with an edit (part 4).

Save each prompt in the batch folder as `prompts/<ad-name>.txt`. The script reads it from there, and the person can see exactly what was sent.

## 3. People in the picture

**Never ask the model to draw the person.** A generated face that is supposed to be a real person comes out slightly wrong, and it reads as fake.

Do it in two steps.

**Step A: design with a stand-in.** Where the picture has a person, describe a plain stand-in ("a woman in her forties, shoulder-length dark hair, plain white shirt, looking at the camera"), roughly matching the person's age and look so the layout fits. Make the versions. The person picks the layout they like.

**Step B: put their real photo on the pick.** Only on the designs they picked. Send two reference pictures to the editing model, in this order: the picked design, then their photo. Prompt:

```
The first image is an advertisement with a stand-in person. The second image is a real photo of the person who should be in it. Replace the stand-in in the first image with the person from the second image. Keep their face, hair, skin and expression exactly as in the photo: it is a real photograph, keep it photographic and sharp, do not smooth, restyle or change the face in any way. Keep everything else in the first image exactly as it is: the layout, the background, and every word of text, letter for letter. <shape> image.
```

**The photo.** Ask for a clear, recent photo, facing the camera, good light, head and shoulders, nothing covering the face. Keep it in `ads/2-creative/_my-photos/`. Open it and check it is the right way up before using it. Tell the person once, before the first time: "To put your face on the ad, your photo is sent to KIE.ai. Is that okay?" Wait for a yes.

**Only the person judges their own face.** Show the result beside their photo and ask "Does this look like you?" Never mark it finished yourself.

**It gets harder when the person is small in the picture.** The smaller the face, the more the model redraws it. Layouts where the person fills a third of the frame or more work best.

**Two tries, then stop.** If two tries do not look like them, do not keep spending. Give them the picked design, their photo and the prompt above, and say they can run it in any image tool they already use and drop the result into the batch folder. Or offer the layout without a person.

Anyone else's face (a customer, a team member) needs that person's yes. Never a famous person, never a competitor.

## 4. Editing a picture you already have

Use the editing route (the script's `--ref`) to change one thing and keep the rest:

- **New hook line on an approved ad**: one reference, the approved ad. Prompt: "Edit this advertisement. Keep everything identical: <list every element: the person, the background, the supporting line, the button line>. ONLY replace the large headline text with: "<new line>", same position, size, colour and style." List what must stay; an edit with no list redraws the whole picture.
- **Placing a real logo or a real screenshot**: two references, the design first, then the file. Say exactly where it goes and that it must not be changed.

Keep the original untouched as version 1. Never run an approved picture through the model just to "refresh" it; every pass softens it.

## 5. Modelling on a competitor's ad

You keep the idea of the layout. You do not copy the ad.

1. Look at the competitor's picture (the link on its Competitor Ads row, a saved copy in `ads/1-research/creative/`, or a screenshot from the person).
2. Write down its structure in words: the shape, where the hook sits, where the person or product sits, how much of the frame is text, the kind of background, the order the eye moves in. This is the part you keep.
3. Write a new prompt from that structure using the person's own colours, words, offer and photo.

**Never send the competitor's picture to the image model as a reference.** *Why: a model given their picture reproduces their picture. Describing the structure in words and building it fresh is what keeps the result the person's own.*

Never carry over: their logo or name, their face or their customers' faces, their exact words, their numbers or claims, their product shots, their brand colours when those are recognisably theirs.

## 6. Check every picture before showing it

Open each file and look at it. Do not trust that it worked.

1. **Every word**, letter for letter, against the approved words. One wrong letter means redo.
2. **Nothing extra**: no invented logo, no small nonsense text, no stray button.
3. **Hands, eyes and teeth** on any person look normal.
4. **Does it look like the design you asked for?** If the result has nothing in common with the reference pictures you sent, the model ignored them. Say so and check the model's settings before trying again; do not just re-roll.
5. **The picture rules in `compliance.md`**: no before and after body image, nothing fake, nothing borrowed.

If the same word keeps coming out wrong after two tries, stop re-rolling. Make the picture with that text left out and tell the person to add the line in any design tool, or make it shorter.

Show only pictures that pass. Keep the ones that failed in `drafts/` anyway; they show what the model does with a given prompt.
