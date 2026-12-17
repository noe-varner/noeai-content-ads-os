---
name: noeai-setup
description: Sets up the NoeAI Content and Ads OS for a new person. Builds their workspace folder, saves who they make content for, links their Notion content brain and starts their team of agents. Use when they say "set this up", "set up the content OS", "noeai setup", or open the installer folder for the first time.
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

Save 1 to 3 in `reference/customer.md`, 4 in `reference/offer.md`, 5 and 6 in `reference/voice.md`, 7 and 8 in `reference/config.md` (the Researcher adds the competitors to Sandcastles in its own lesson). If they do not know an answer, leave the line blank and tell them which agent will be weaker because of it. Never fill a blank with a guess.

## Step 4: Apps come later

Do not check, list or ask about paid apps during setup. Each lesson introduces the one app its agent needs and why, and each agent checks for its own app the first time it runs. Setup needs only Notion (step 5).

## Step 5: Link their Notion content brain

Ask them to duplicate the Content & Ads OS template into their Notion (the link is in the lesson), then share it with their AI app's Notion connection.

The template is one database, **Content & Ads OS**, with four lists inside it. Find them by name: **Content Pipeline** (organic videos), **My Content**, **Competitor Outliers**, **Ad Pipeline** (ads, kept separate). Save each id in `reference/config.md`. Read one back to prove it works. If you cannot find one, say which, and stop this step there.

## Step 6: Start the team

Tell them: open the new folder in your AI app. That session is their **Content Agent**, the lead. It reads `.claude/agents/content-agent.md`.

Then start all seven teammates under it, one after another, the way the Content Agent's file describes: researcher, ideator, scripter, editor, poster, trial-reels, dm-flow. Give each its name and tell it to read its own file in `.claude/agents/` and wait. A teammate does no work at setup; it only introduces itself in one line.

Count them. If fewer than seven started, say which ones did not and why. Do not report a full team unless you can list all seven.

## Step 7: Say what happened

Give them a short list:
- where their folder is
- which of the seven teammates are running
- what is still blank in `reference/`
- the one thing to do next (the first lesson's task)

## Never

- Overwrite a file they already have.
- Post, schedule, send a message or turn on a flow during setup.
- Change anything in their accounts.
- Say a step worked without checking it.
