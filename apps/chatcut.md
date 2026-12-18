# Connect ChatCut

## What it is for
The video editor. The Editor cuts your recording, adds overlays and exports the finished short here.

## What you do
1. Download ChatCut Desktop (Mac) from https://chatcut.io , open it and sign in.
2. Leave it open.
3. Type: **connect ChatCut**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It asks ChatCut for your project list. An answer means it is connected. If the connection is closed, open ChatCut and sign in, then try again.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: a cut plan (what to keep, what to cut, where overlays go) that you follow in any editor.

## What gets written down
In `reference/config.md`, under "Apps connected": `ChatCut (editing): yes`.

## More
Full checks and the editing style are in the `noeai-shortform-editor` skill, `references/setup-and-style.md`.
