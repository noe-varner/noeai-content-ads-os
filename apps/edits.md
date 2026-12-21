# Connect Edits

## What it is for
Instagram's own editing app. Used last, for the text hook and the music, so they are native to Instagram.

## What you do
1. Install Edits, Instagram's free video app. Search "Edits" in the App Store, or get it from https://www.instagram.com/edits Sign in with your Instagram account.
2. Type: **connect Edits**

Your agent asks one question first: "Do you have Edits on a Mac, or only on your phone?"

### On a Mac: your agent works inside Edits

**Words used here.** *Automation* is a switch inside Edits that lets another app on the same computer control it. The *address* is where Edits listens on your own Mac; it starts with `http://127.0.0.1`, which means "this computer", so nothing leaves your Mac. The *access token* is a long password that proves it is you. The *Terminal* is a window where you paste a command.

Your agent walks you through these one at a time:

1. Open Edits on your Mac. Go to **Settings**, then **Automation**, and switch it on.
2. That screen now shows two things: an **address** and an **access token**. Read the address out to your agent (it is fine to paste the address into the chat). **Do not paste the token into the chat.**
3. Your agent gives you one line to paste into the Terminal, with your address already in it. It looks like this:
   ```
   claude mcp add --transport http --scope user edits <your address> --header "Authorization: Bearer PASTE-TOKEN-HERE"
   ```
   Open the Terminal panel in your AI app (or the Terminal app on your Mac), paste the line, replace `PASTE-TOKEN-HERE` with your token from Edits, and press Return.
4. Start a new chat in this folder (a connection added while a chat is open only shows up in the next one), and type **connect Edits** again. Your agent checks it and tells you it worked.

Why the Terminal, and not your AI app's Connectors page: that page can only reach addresses on the internet, and Edits lives on your own Mac.

Where the token goes: into your AI app's own settings on your computer. It is never written into this folder, your Notion, or the chat. If you ever paste it into the chat by mistake, switch Automation off and on again in Edits to get a new one, and redo step 3.

Edits only answers while it is open and Automation is on. If your agent says it cannot reach Edits later, open the app and check the switch. If Edits shows a different address or token after an update, redo step 3 with the new ones.

If the Terminal says `command not found: claude`, tell your agent. You can either install Claude's command-line tool from https://claude.com/claude-code and try again, or use the phone path below for now.

### Only on your phone: you do the last step by hand

Nothing to connect. When a video is ready, your agent gives you the exact text hook, where the captions sit, and how loud the music should be. You add them in Edits on your phone, export, and tell your agent it is done. The steps are in the `noeai-shortform-editor` skill, `references/finish-in-edits.md`.

Your AI app never sees your Instagram password. You sign in inside Edits itself.

## How the agent checks it
It asks Edits one harmless question: what is on screen right now (the tool is called `appState`; it reads and changes nothing). An answer means it is connected. The full check is in the `noeai-shortform-editor` skill, `references/setup-and-style.md`. If your AI app cannot reach Edits, you add the text hook and music by hand; the steps are in `references/finish-in-edits.md`.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: everything except the text hook and music, which you add by hand in Edits.

## What gets written down
In `reference/config.md`, under "Apps connected": `Edits (text hooks and music): yes` when your agent can work inside Edits on your Mac, or `by hand` when you use the phone path. The address and the token are never written there.

## More
Nothing is exported or posted from Edits without your yes.
