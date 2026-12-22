# Connect Edits

## What it is for
Instagram's own editing app. Your Editor can do a whole edit inside it ("edit this in the Edits app"), or use it last on a cut made in ChatCut, for the text hook and the music, so they are native to Instagram.

## What you do
1. Install Edits, Instagram's free video app. Search "Edits" in the App Store, or get it from https://www.instagram.com/edits Sign in with your Instagram account.
2. On a Mac, follow the six steps below. On a phone only, type: **connect Edits**

If you paste the copy from Edits (steps below), your agent goes straight to setting it up. If you only type **connect Edits**, it asks: "Do you have Edits on a Mac, or only on your phone?"

### On a Mac: your agent works inside Edits

**Words used here.** The *automation server* is a switch inside Edits that lets another app on the same computer control it. It only listens on your own Mac (its address starts with `http://127.0.0.1`, which means "this computer"). The *access token* is a long password that proves it is you.

1. Open Edits on your Mac. Click **your name**, then **Automation**.
2. Switch on **Enable automation server**.
3. Under the list of apps, pick **Claude Code**, press **Connect**, then press **Copy**.
4. Come back to your Editor Agent's chat and **paste** what you copied. Send it.
5. Your agent sets up the connection from there. It first checks whether Edits is already connected, so pasting twice does no harm. It never runs what you pasted as it is: it reads two things out of it, the address and the access token, checks that the address is on your own computer, and builds the connection itself. Anything else in the paste is left out, and it tells you what it left out. It then checks that the connection was really saved before it tells you so. If it was not, it says that plainly and asks you to press Copy and paste again.
6. Ask: **Are you connected to Edits?** If it says yes, you are done. If it says the connection is set up but it cannot see Edits yet, start a new chat in this folder and ask again. A connection added while a chat is open sometimes only shows up in the next one.

What you pasted has your access token in it. Your agent uses it once to set up the connection in your AI app's own settings on your computer, and never writes it into this folder, your cards or your Notion. Treat that chat like a password: do not share it or screenshot it. If you ever think the token got out, switch the automation server off and on again in Edits to get a new one, and paste the new copy.

Edits only answers while it is open and the automation server is on. If your agent says it cannot reach Edits later, open the app and check the switch. If Edits shows a new token after an update, do steps 3 and 4 again.

### Only on your phone: you do the last step by hand

Nothing to connect. When a video is ready, your agent gives you the exact text hook, where the captions sit, and how loud the music should be. You add them in Edits on your phone, export, and tell your agent it is done. The steps are in the `noeai-shortform-editor` skill, `references/finish-in-edits.md`.

Your AI app never sees your Instagram password. You sign in inside Edits itself.

## How the agent checks it
It asks Edits one harmless question: what is on screen right now (the tool is called `appState`; it reads and changes nothing). An answer means it is connected. The full check is in the `noeai-shortform-editor` skill, `references/setup-and-style.md`. If your AI app cannot reach Edits, you add the text hook and music by hand; the steps are in `references/finish-in-edits.md`.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: everything except the text hook and music, which you add by hand in Edits.

## What gets written down
In `reference/config.md`, under "Apps connected": `Edits (text hooks and music): yes` when your agent can work inside Edits on your Mac, or `by hand` when you use the phone path. The token is never written there.

## More
Nothing is exported or posted from Edits without your yes.
