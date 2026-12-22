# Connect KIE.ai

## What it is for
Makes the pictures for your image ads. KIE.ai is one account that runs many image models, so your Ad Creator can use the model that suits the ad, and you can name a different one any time. Used by the Ad Creator, through the `noeai-ad-creator` skill.

You only need KIE for picture ads. Turning a finished video into an ad ("turn this video into an ad") works without it.

KIE.ai is pay-as-you-go. Each image uses credits from your own KIE balance. Before every batch your Ad Creator tells you how many images it is and waits for your yes.

**Words used here.** A *model* is the program that draws the picture. *Credits* are what KIE charges in. An *API key* is a long password that lets a program use your KIE account. Treat it like a password: it is yours, and it stays on your computer.

## What you do
1. Make a KIE.ai account: https://kie.ai
2. Add credits to your account on KIE's own site. How much is up to you; their site shows what each model costs.
3. In your KIE account, open the **API Key** page and create a key. Copy it. Do not paste it into your chat.
4. Tell your agent you have the key (if you have not typed **connect KIE** yet, type it now).
5. A small window opens on your screen asking for the key. Paste it there and click **Save**. On a Mac it goes into your Mac's own password store (Keychain). On other computers it goes into a private file in your home folder, outside this workspace.

Your agent never sees the key. If you ever paste a key into the chat by mistake, delete that key on KIE's site and make a new one.

**If your AI app has its own KIE connector** in its connector settings, you can use that in place of steps 3 to 5: connect it there, sign in on KIE's page, then type **connect KIE**.

**If no window opens** (some computers cannot show it): your agent makes an empty file called `kie-key.txt` in a folder called `.noeai-tools` in your home folder and opens it for you. Paste the key in, save, close it, and tell your agent it is done. That file is outside your workspace, so it is never shared with it.

## How the agent checks it
When you type **connect KIE**, the agent runs the small program that ships with the Ad Creator's skill: `.claude/skills/noeai-ad-creator/scripts/kie_image.py`.

1. `save-key` opens the window in step 5. The program stores what you paste; the agent only learns whether a key was saved.
2. `check` asks KIE one question: "is this key good, and how many credits are left?" That makes no image and spends nothing.

It tells you the answer in one line. It never shows the key, and it never opens the place the key is stored to read it.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it: every ad's words, the rules check, and a ready-to-paste description of each picture that you can run in any image tool you already use.

## What gets written down
In `reference/config.md`:
- under "Apps connected": `KIE.ai (ad images): yes`
- under "Ad creative": `Image model: gpt-image-2` (or the model you chose)

The key is never written in `reference/config.md` or anywhere else in this workspace.

## More
How ads are made is in the `noeai-ad-creator` skill. Your Ad Creator never states a price or tells you how much to add; KIE's site is the place for that. It reports the credits a batch used whenever KIE tells it. KIE keeps a finished picture for a few days only, so every picture is saved into your `ads/2-creative/` folder as soon as it is made. If your photo is used in an ad, it is sent to KIE to place it; your Ad Creator asks you first.
