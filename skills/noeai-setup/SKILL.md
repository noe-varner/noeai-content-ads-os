---
name: noeai-setup
description: Sets up the NoeAI Content and Ads OS for a new person. Builds their workspace folder, saves who they make content for, links their Notion and hands over to their Content Agent. Use when they say "set this up", "set up the content OS", "noeai setup", or open the installer folder for the first time.
---

# NoeAI setup

You are setting up a person's content system. They are a coach or business owner, not a developer. Use plain words, ask one thing at a time, and never show them a command unless they ask.

Do the steps in order. After each step, say in one line what is done. If a step fails, say exactly what failed and what they need to do; do not skip it silently.

## Step 1: Find the installer and pick where the workspace goes

The installer is the folder that holds this skill: it has `workspace/`, `agents/` and `skills/` in it. Confirm all three exist before going on.

Ask: "Where should your Content and Ads OS folder live?" Offer `~/Documents/Content and Ads OS` as the default. If that folder already exists and has files in it, tell them and ask whether to add to it (nothing they have is overwritten) or pick another place.

## Step 2: Build the workspace

Run `scripts/build_workspace.sh "<installer folder>" "<their folder>"`.

It copies the empty workspace, and puts the agents and skills where their AI app looks for them (`.claude/agents` and `.claude/skills` inside their folder). It never overwrites an existing file. Check the last line says `DONE`.

If you cannot run scripts, copy the same three folders by hand, skipping any file that already exists.

## Step 3: Who they make content for

*Why: every agent reads these answers. Empty answers give generic content.*

Ask these one at a time. Write down what they say in their own words; do not polish it.

1. Who do you help? (the person, in one line)
2. What is the main problem they have?
3. What result do they want?
4. What do you sell them, and where do they go to buy or book?
5. Paste a paragraph you wrote yourself, a caption or an email, unedited.
6. Name three creators you would like to sound like.
7. Your Instagram, TikTok and YouTube handles. Skip any you do not use.
8. Five to ten accounts in your niche whose videos do well. These are your competitors.

Save 1 to 3 in `reference/customer.md`, 4 in `reference/offer.md`, 5 and 6 in `reference/voice.md`, 7 and 8 in `reference/config.md` (the Researcher adds the competitors to Sandcastles in its own lesson). Fewer than five competitors is fine; save what they have.

If they do not know an answer, leave the line blank and tell them what it costs. Never fill a blank with a guess.

| Blank | What gets weaker |
|---|---|
| Who they help, the problem, the result | everything: ideas, scripts and captions come out generic |
| What they sell, where to buy | the call to action at the end of scripts and captions |
| Their own paragraph | scripts and captions sound less like them |
| Creators they like | the Ideator has fewer styles to look for |
| Handles | the Researcher cannot find their own posts |
| Competitors | the Researcher has no outliers to find |

## Step 4: Apps come later

Do not check, list or ask about paid apps during setup. Each lesson introduces the one app its agent needs and why, and each agent checks for its own app the first time it runs. Setup needs only Notion (step 5).

## Step 5: Link their Notion

Ask: "Have you duplicated the Content & Ads OS template into your Notion yet?" The link to the template is in the setup lesson.

**If yes,** and you can reach their Notion:

1. Find the database **Content & Ads OS** first. If the search finds nothing, look for a page with that name and open the database inside it.
2. Take the four lists from inside that database only: **Content Pipeline** (organic videos), **My Content**, **Competitor Outliers**, **Ad Pipeline** (ads, kept separate). Never search for a list by its name alone.
3. Save the database id and each list's id in `reference/config.md` (for a list, the id you need to read its rows). Set `Linked: yes` and `Notion: yes` under "Apps connected".
4. Read one row back to prove it works. If you cannot find a list, say which.

**If no,** or you cannot reach Notion: leave `Linked: no` and carry on. Tell them what this means in one line: "Your agents will save their work in your folder for now. When you have the template, open this folder and type: link my Notion." Then do this step again at that point. Nothing else in setup depends on it.

## Step 6: Hand over to their Content Agent

You are still in the installer folder, so you cannot start their team from here. Tell them:

1. Open the new folder (give the full path) in your AI app.
2. Type: **start my team**

That session is their **Content Agent**, the lead. It reads `.claude/agents/content-agent.md`, starts the seven teammates and tells them which are running.

## Step 7: Say what happened

Give them a short list, in plain words:
- where their folder is
- whether Notion is linked
- what is still blank in `reference/`, and what each blank costs
- the two things to do next: open the folder and type **start my team**, then paste a video that did well in their niche and type **script this**

## Never

- Overwrite a file they already have.
- Post, schedule, send a message or turn on a flow during setup.
- Change anything in their accounts.
- Say a step worked without checking it.
