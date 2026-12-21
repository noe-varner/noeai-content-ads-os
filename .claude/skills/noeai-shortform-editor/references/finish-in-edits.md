# Finish in Edits, then save three files

Sections 1 to 3 run after the person approved the cut in review (SKILL.md step 8), and again for each hook version (step 9). When the whole edit is being done inside Edits (`edit-in-edits.md`), that file sends you here for the captions, the text hook and the music: do them in the project that already holds the cut, and skip the ChatCut export and step 1 of section 2. Section 4 runs once, when every version is finished (step 10). Every style value comes from `## Editing style` in `reference/config.md`. If Edits isn't connected, give the person each setting below and they do it by hand; then continue from "The three files".

## 1. The text hook: three options if the card has none

If the card's Script has a **Text Hook:** line, use it word for word. If not:
1. Read the spoken hook and the card's Format.
2. Write three options. Each restates the spoken hook as a short, bold claim, or names the problem the video solves without giving the answer away. Mix one-liners with one two-line "how to" version (see below). Use their words from `reference/voice.md`, and no income promises.
3. Show them the three and let them pick or write their own. Write the one they pick into the card's Script as the **Text Hook:** line.

## 2. Build it in Edits

Export the approved timeline from ChatCut first (`export` with `resolution` 1080p and `outputPath` = the full path of the video's `export/` folder plus `cut-final.mp4`, or `cut-final-hook2.mp4` for hook 2; wait with `track_progress`). Then in Edits:

1. **New project** named `<video title> - Hook 1`, and add `cut-final.mp4`. (Through the Edits tools: `newProject`, `renameProject`, `addMedia` with `audioKind:""`.)
2. **Captions:** generate them from the video (`generateCaptions`, source video, language theirs). Read them through and fix every misheard name or tool. Style: their caption font, size and height. Start from the "Simple" caption style (`setCaptionStyle`) and change the font, rather than from a fancy preset, which can keep its own font. Each caption is styled on its own, so do every one (`captions` lists their ids): the font with `setTextFont`; the height and size together with one `setTransforms` call, one entry per caption, `x` 0.5, `y` their caption height, `scale` their caption size. Never put the caption size into `setTextStyle`: that tool's `size` is the font's own size (84 on a new caption), and a small number there makes the caption vanish. Check a frame (`captureFrame`): the captions sit just under the chin. If the chin sits lower on this take, move them down to just under it.
   - **No captions** on a list video where the list is the on-screen text.
3. **Text hook:** their text hook style, on screen for the spoken hook (about 4–5 s), centred. (`addText` with `atSeconds` 0 and the `duration`; `setTextFont`; `setTextStyle` for `size`, `color` and `alignment` center; the pill with `setEmphasis` style `backgroundPill` and its `color`; the height with `setTextPosition`, `x` 0.5.)
   - It must fit on two lines. If it wraps to three, lower the size one step at a time until it fits. Never change their words to make it fit.
   - **Two-line "how to" hook:** the promise on the main pill ("HOW TO GET YOUR FIRST 10 CLIENTS"), and the qualifier smaller, in brackets, black on a white pill just under it ("(WITHOUT PAID ADS)").
   - Put a line break where the meaning splits, not where the line happens to run out.
4. **Music:** a trending instrumental from Instagram's music library, no vocals (vocals fight their voice). Start at their music volume (`setVolume`). Find one with `listMusicTracks` (`query` "instrumental", `tab` `""`, `license` `any`), place it with `addSongToComposition` (`track` its title, `audioAssetId` from the list); it cuts itself to the video's length. Move its start point with `slipClip`; shorten it with `trim` side right.
   - **If the song will not load** (a download error): try one other song. If that fails too, don't hold the edit up: export without music, tell them in one line, and ask them to pick the song themselves in Edits' music library, then carry on from step 5.
   - A remake of someone else's video uses the same song, picked from Instagram's music library inside Edits. Never lift the sound off the other video's file.
   - If nothing trending is instrumental, use the last instrumental they approved and tell them.
   - **Licensed music must end before 60 seconds.** On a video over a minute, trim the music to stop before 60 s. *Why: Edits saves a video with more than 60 s of licensed music without the music, and says nothing. The only sign is a small warning triangle on the music track.*
5. **Save and hand it to them.** `saveProject`, leave the project open, and tell them its name. They look at it and change whatever they want in Edits.
6. **Their changes win.** Read the project back (`elements`) before exporting. If they reworded or resized the hook, swapped the song or moved the captions, keep it exactly, and update `## Editing style` if it is a lasting change. Find the music by its title: if they swapped the song, the old element is gone.
7. **Export only after they say it is approved in Edits.** 1080 × 1920, high quality: `setExportSettings` with `resolution` `1080x1920`, `resolutionType` `HD`, `aspectRatio` `nineBySixteen`, `quality` `high`, `frameRate` the project's and `dynamicRange` `sdr`, then `export` with the full `path`, then `exportStatus` until its `state` is `complete` (`export` answers "ok" before the file exists; a `state` starting with `error` means nothing was saved). A rough export to show them is fine; the final one waits for the yes.

## 3. The three files

*Why three: Instagram's library music can't be used in paid ads. If this video ever runs as an ad, it needs a version with no music. And the raw is kept so it can be re-cut.*

Save them where `## Editing style` says finished files go:

1. **Final with music:** the Edits export, named `<video title> - Hook N.mp4`.
2. **No music, for ads:** in Edits, set the music's volume to 0, export again, then set the volume back. Name it `<video title> - Hook N - NO MUSIC.mp4`. It never goes where it could be posted by mistake.
3. **Raw:** the original recording, unchanged, from `raw/`.

Edits may save a `.mov`. That is fine to keep; if they want `.mp4`, it is the same video in another wrapper.

**Check the music:** `python3 scripts/music_check.py "<final>" "<no music>"` (final first). "OK" means the final has music and the other doesn't. "FAIL" says what went wrong: music dropped (trim it under 60 s and export again), music still on in the no-music file, or the files the wrong way round. "UNSURE" means watch both with sound on. Without Python, play both with sound on.

**Check the last word:** play the final's last two seconds. The last word said must be the script's last word, whole.

## 4. The card, and the move

Once, after every hook version is finished, and only after the person has said the video is approved:

1. Fill the **Video files** section at the very top of the card, one line each: final with music, no music for ads, raw. If the files are in a cloud folder, use their share links; if they are only on this computer, write the file paths. One final and one no-music line per hook version. *Why: people open a card to find the video. Links buried lower down read as missing.* Never add a second Video files section lower down; replace the lines.
2. If the files have share links, also put the final's link in **Final File URL** and the raw's in **Raw File URL**.
3. Move the folder to `content/shortform/7-ready-to-post/` and set Status to **Ready to Post**, in the same step. Read the card back and check the Video files section is the first thing on it.
4. Say the Poster is next. Don't post, schedule or write the caption.

If they ask for a fix after this, re-export from the same Edits project and replace the file in place, so the card's link keeps working.
