# Connect Edits

## What it is for
Instagram's own editing app. Used last, for the text hook and the music, so they are native to Instagram.

## What you do
1. Install Edits, Instagram's free video app. Search "Edits" in the App Store, or get it from https://www.instagram.com/edits Sign in with your Instagram account.
2. Type: **connect Edits**

Your AI app never sees your password. You sign in on the app's own page.

## How the agent checks it
It follows the Edits check in the `noeai-shortform-editor` skill, `references/setup-and-style.md`. If your AI app cannot reach Edits, you add the text hook and music by hand; the steps are in `references/finish-in-edits.md`.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: everything except the text hook and music, which you add by hand in Edits.

## What gets written down
In `reference/config.md`, under "Apps connected": `Edits (text hooks and music): yes`.

## More
Nothing is exported or posted from Edits without your yes.
