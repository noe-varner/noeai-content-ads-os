# The four formats

Every format starts with SKILL.md steps 1–4 (the dead-space cut) and ends with steps 6–10 (check, review, Edits, hook versions). This file only says what goes on top of the picture. Positions and colours come from the `## Editing style` section of `reference/config.md`.

**Placing an image** (any format): `push_asset` the file, then `edit_item` add `{type:"image", assetId, trackId:"V2", startFrame, durationFrames}` plus position and width inside one of the two image boxes. Pass width only; the height follows. Each image goes on a track above V1, starts on the first syllable of the word it shows, and ends at the next visual or the next point.

---

## Phone take

**What it is:** one take filmed on the phone, talking to the camera, and when they need to show something they turn the phone round and film it (their screen, a post, a product). The showing is already in the take.

**The edit:** the dead-space cut, then Edits (captions, text hook, music). That's all. No overlays, no graphics, no zooms. *Why: it is meant to look raw. Extra graphics make it look like an ad.* Add visuals only if they ask.

**Watch for:**
- Several spoken hooks back to back at the start. Read the card: those are hook versions.
- At the hook-to-body join the camera keeps rolling while they turn the phone. Start the body on the first frame of the screen, not the last selfie frame.
- Their face often sits low when they hold the phone close. Captions may need to go lower than their saved height (on a close phone take, something like y 0.75) so they don't sit on the mouth. Check a frame.

---

## Selfie with proof

**What it is:** a selfie about a tool, a system or a result, with real proof floating over the shot. Overlays only: the picture never splits in two.

1. **Hook: show what the hook names.** If the spoken hook names a tool or brand, put its real logo (two at most, side by side) in the chest box from their first word to the end of the hook. If it names nothing with a logo, the hook stays face only.
2. **Body: prove every claim.** Each point that names a feature, a tool or a result gets a real screenshot or screen recording of exactly that, as a card in the top or chest box. A tall screenshot gets cropped to the part that proves the point; it doesn't grow over the eyes. A list said out loud ("automations, funnels, pipeline") gets one card per item, each on its word, even if each is under a second.
3. **Cards pop in, not cut in, if you can.** A card that scales up from about 80% with a short soft whoosh (ChatCut's sound library, `browse_library`) feels finished; a still image that hard-cuts on looks cheap. ChatCut can animate an image in (check `inspect_item` for its animation settings) or make a small motion graphic. If neither works, a clean hard cut on the word is fine.
4. **Pacing:** in the body, something changes about every 2–4 seconds (a new card, back to the face). The payoff line and the call to action land harder on the face alone.
5. **Their own platforms show their own account.** A screenshot of their DMs, posts or bookings comes from their real profile. Other people in it get blurred or placeholder names, never a real customer's name or message without permission.
6. **Optional:** one reaction GIF on a real punchline, only one they picked. A count graphic when they count out loud ("5, 10, 20"), in their accent colour.

**Ask for the screenshots before building.** Real screens are the whole point; a built mock-up is the fallback, and it never shows invented results.

---

## List video

**What it is:** counting through a list ("my 5 favourite tools").

**Version A, a few items with proof:**
- During the spoken hook, one graphic that shows the whole list at once (a row of the item logos), in the chest box.
- For each item, a small label (number and name) in the top box for that item's whole section, so the viewer always knows which number they're on. It starts after the text hook is gone.
- The item's real screens in the chest box, each on the word that names it.
- Get the word times from ChatCut's transcript of the cut (`find_transcript` or `inspect_asset` transcriptRanges), never by guessing. *Why: a screen that lands a second late feels broken.*
- No box or grey panel behind screenshots: they float, with rounded corners.

**Version B, a long text list down both sides ("30 things I…"):**
- Each item appears as white text with a thin black outline on the frame of the word it starts on, and stays. Half the items fill down the left side, half down the right.
- It may cover the edge of the face a little, not the eyes or mouth.
- No captions on this one: the list is the text. Two layers of words fight each other.
- If it copies a reference video, show the person the reference first and use its song.

**Before review:** each item's screens land within a tenth of a second of the word, every label shows the right number, and nothing got split in two by a later edit (list the tracks with `preview_timeline` after any ripple edit).

---

## Talking head

**What it is:** talking on a camera that doesn't move (tripod, desk, sitting or standing).

**The edit:** the cut, plus a zoom rhythm: an instant 20% punch-in, back out, about every 2–3 seconds where they hold still. *Why: a still camera with no change for ten seconds feels slow; the zoom is a cut without a new shot.*

How:
1. Duplicate the timeline first (`manage_timelines` duplicate, named `<name>-zoom`) so the version without zooms stays.
2. Find the stretches where their head stays in the same place for more than about 2.5 s (look at `preview_timeline` frames).
3. In those stretches, split the V1 clip every 2–3 s and make every other piece 120% size, centred on the face (`edit_item`; read one item with `inspect_item` first to see its size and position fields). No ease: it is a cut.
4. Check the frame before and after each zoom: face still centred, no black edge, no overlay sitting on the head when zoomed in.

Overlays, if any, follow the Selfie with proof rules and the image boxes.
