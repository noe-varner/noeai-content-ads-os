# First run: the apps, and the person's editing style

Do this once, before the first edit. Then read the saved style from `reference/config.md` before every edit.

## 1. Check the apps

Check each one and say the result in one line. If one is missing, say what still works and point them to the Editor lesson. Write `yes` or `no` next to each in the **Apps connected** list in `reference/config.md`.

| App | What it does here | How to check | Without it |
|---|---|---|---|
| **ChatCut Desktop** (free download, Mac) | The editor: the timeline, the cut, overlays, exports. Its transcription needs them signed in. | Call `get_active_project` or `list_projects`. An answer means it is connected. "Connection closed" means: open ChatCut, sign in, then reconnect it in their AI app. | You can still plan the cut with `scripts/cut_plan.py` and give them the list of keep ranges, but they place the clips by hand in any editor. Say so plainly. |
| **Edits** (Instagram's editing app; Mac or phone) | Captions, text hook, music from Instagram's library, the final export. | If their AI app lists Edits tools (names like `newProject`, `addText`, `generateCaptions`), call one read-only tool such as `appState`. On a Mac, Edits must be open with Settings → Automation turned on. | Everything in `finish-in-edits.md` can be done by hand in Edits (Mac or phone). You give them the exact text hook, caption position and music volume, they do it, and they tell you when it is exported. |
| **Python 3** (comes with Apple's free Command Line Tools) | Runs the two small scripts. | `python3 --version` | `cut_plan.py`: use ChatCut's clean-up (SKILL.md step 4). `music_check.py`: watch the two files with sound on. |

Nothing else is needed. Don't install anything for them without asking.

### Connecting Edits ("connect Edits")

Follow `apps/edits.md`, one step at a time, waiting for "done" after each. What you do at each point:

1. Call `appState` first. If it answers, Edits is already connected: say so, write `Edits (text hooks and music): yes` in `reference/config.md` and stop.
2. Ask: "Do you have Edits on a Mac, or only on your phone?" Phone only: say "Then you do the last step by hand, and I give you the exact settings each time", write `by hand`, and stop. Nothing is wrong with this path.
3. Mac: have them open Edits → **Settings** → **Automation** and switch it on. Ask for the **address** only: "Paste me the address it shows. Do not paste the token."
4. Give them the line to paste in the Terminal, with their address filled in and the token left as `PASTE-TOKEN-HERE`:
   `claude mcp add --transport http --scope user edits <address> --header "Authorization: Bearer PASTE-TOKEN-HERE"`
   They paste it, swap in their token, and press Return. You do not run this line yourself, because you would have to be given the token to do it.
5. Tell them: "Now start a new chat in this folder and type connect Edits again." A connection added mid-chat is not visible to the chat that was already open.
6. In the new chat, step 1 answers. Say: "Edits is connected. I can add your captions, text hook and music for you."

**The token.** Never ask for it, never repeat it, never write it into any file in this folder, `reference/config.md`, a card or Notion. If they paste it into the chat anyway, do not use it: tell them to switch Automation off and on in Edits to get a new one, then redo step 4. *Why: anything in the chat or the folder can end up shared; the token lets another app drive their Instagram editing app.*

**If it stops answering later:** Edits is closed, Automation is off, or the address or token changed after an update. Ask them to open Edits and look at Settings → Automation. Changed values mean redoing step 4 (first `claude mcp remove edits --scope user`).

**`command not found: claude`:** their computer does not have Claude's command-line tool. Offer the two choices in `apps/edits.md` (install it from the official page, or work by hand for now). Never try another way of storing the token.


**Money:** ChatCut can also generate video, images, voices and music. Those cost credits. Never use any of them without telling the person the price first and getting a yes for that one job. The steps in this skill never need them.

## 2. Save their editing style

Ask these one at a time. Offer the starting point in brackets: it is what the course's own videos use, and it works. They can change any of it later, and when they move something by hand in Edits or ChatCut on an approved video, their placement wins: update the config to match.

Save the answers under a `## Editing style` heading at the end of `reference/config.md`:

```
## Editing style
- Graphic colours: background ___, accent ___, text on the accent ___
- Graphic font: ___
- House edit recipe (a file to follow on every video, if they chose one): ___
- Review page explained: ___
- Eye line (where their eyes sit, pixels down a 1920-tall frame): ___
- Captions: height ___ (Edits position y, 0 to 1), size ___, font ___
- Text hook: font ___, text colour ___, pill colour ___, size ___ (one line: ___), height ___, capitals yes/no
- Music volume to start at: ___
- Image boxes: top box ___, chest box ___
- Where finished files go: ___
```

| Setting | Starting point | Why |
|---|---|---|
| Graphic colours | Their brand colours. If they have none: a near-black background `#1A1A1A` with white text, and one accent colour they pick | One accent colour reads as a brand; five read as clutter. |
| Eye line | About 655 px down (a third of the way) | The face sits where people look first, and leaves room above for an image and below for captions. This is set when filming: if their eyes sit much lower, tell them to hold the phone higher and farther away. Don't zoom more than 10% to fix it; a 1080p video goes soft. |
| Captions | Edits position y 0.55 (just under the chin, about 1055 px), size 0.62, Edits font `IGUIBetav9-Regular`, white, outline, animation "short hard cut" | Under the chin is read with the face. Low on the screen sits under Instagram's own caption text. |
| Text hook | Edits font `IGUIBetav9-Bold`, white text on a red `#FF0000` pill, size 24 (22 for one line), position y 0.242, capitals, no animation | It looks like native Instagram text and sits between the top image box and the eyes. |
| Music volume | 18% (`0.18`) | Loud enough to feel, quiet enough that every word is clear. |
| Top image box | x 160–920, y 220–420 | Above the head, clear of Instagram's top bar. |
| Chest image box | x 285–795, y 1150–1490 | Under the captions, clear of the buttons and the description. |
| Where finished files go | The video's `export/` folder. If they use Google Drive, Dropbox or iCloud, the folder they name | The card links to the files, so they must be somewhere the person can open. |

## 3. The screen, in one picture

All numbers are pixels on a 1080 × 1920 frame from the top-left corner.

- **Instagram covers** the top 210 px, the bottom 420 px, and 150 px down each side (the like, comment and share buttons are on the right). Nothing that must be read goes there. The safe box is x 150–930, y 220–1500.
- **Eyes** in their eye line, **captions** at their caption height, **images** only in the top box or the chest box.
- **Everything gets its own space.** If an image and the captions would overlap, the image moves to the other box. Captions only move to follow the chin.
- While the text hook is up (the first seconds), images go in the chest box: the top is taken.

Before showing any version, check one frame from each part of the video against these zones.
