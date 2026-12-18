---
name: noeai-setup
description: Sets up the NoeAI Content and Ads OS for a new person, in the folder they opened. Starts their team of seven agents, builds their customer guide and offer guide from their documents or their answers, saves how they talk, and links their Notion. Use when they type /noeai-setup, say "set this up", "set up the content OS", "noeai setup", or open this folder for the first time.
---

# NoeAI setup

You are setting up a person's content system. They are a coach or business owner, not a developer. Use plain words, ask one thing at a time, and never show them a command unless they ask.

The folder you are in is their workspace. Everything is already in place: the map (`CLAUDE.md`), the agents (`.claude/agents/`), the skills (`.claude/skills/`). Setup fills in the parts that are about them.

Do the steps in order. After each step, say in one line what is done. If a step fails, say exactly what failed and what they need to do; do not skip it silently.

If `reference/config.md` already says `Setup done: yes`, say so and ask which part they want to redo. Never overwrite a filled-in guide without asking.

## Step 1: Start the team

*Why first: they see their team appear straight away, and it runs while they answer the questions.*

Follow "Starting the team" in `.claude/agents/content-agent.md` exactly: seven teammates, each says its name and job in one line and does no work. Do not wait for all seven before moving to step 2; check back on them at step 6.

Say: "Your team is starting. While they come online, tell me about your business." If your app cannot run separate agents, say this in its place: "This app runs one agent, not a team, so I will do all seven jobs myself. Everything still works. Tell me about your business."

## Step 2: The customer guide and the offer guide

*Why: every agent reads these two before writing a word. Thin guides give generic content.*

Ask once: "Do you already have anything written about your customer or your offer? A customer avatar, an offer doc, a sales page, a welcome email. Drop the files in here or paste the text. If you have nothing written, say so and I will ask you a few questions."

**If they give you documents or text**
1. Read all of it.
2. Fill `reference/customer.md` and `reference/offer.md` section by section, **using their own sentences**. Copy their wording; do not polish or summarise it into marketing language.
3. Save the files they dropped in `reference/sources/` (make the folder) so the originals stay with the workspace.
4. For each section their material does not cover, ask one short question. Stop asking when they say that is all they know.

**If they have nothing written**, ask these one at a time and let them talk. Voice dictation is fine.

Customer:
1. Who do you help? Describe one real person.
2. What does their day look like right now, and what is the problem costing them?
3. How do they describe the problem in their own words?
4. What result do they want?
5. What have they already tried?
6. What makes them hesitate before buying?

Offer:
7. What do you sell? Its name and what it is.
   ("Who it is for" in the offer guide comes from the customer guide. If the offer is for a narrower group, ask who.)
8. What do they get?
9. What is it built to get them?
10. Do you have real results you are allowed to share? Whose?
11. Where do they go to buy or book? Do you say the price in your content? If they do not, write "not said in content" under Price.

Write each answer under its heading in the two guides, in their words.

**Either way**
- Anything they did not know goes under "Not yet known" in that guide, as a plain list. Never fill a blank with a guess.
- If they give an income figure as proof, save it under "Proof you are allowed to use" with whose result it is. Agents may state a real result as that person's result. They never promise it to the viewer.
- Show them both guides and ask: "Is this right? Change anything that is off."

## Step 3: How they talk

1. "Paste something you wrote yourself, a caption or an email, unedited." Save it in `reference/voice.md` exactly as pasted.
2. "Name up to three creators you would like to sound like." Skip is fine.

## Step 4: Their accounts and competitors

1. Their Instagram, TikTok and YouTube handles. Skip any they do not use.
2. Accounts in their niche whose videos do well. Five to ten is ideal; fewer is fine.

Save both in `reference/config.md`. For a handle they do not use, write `none`. Do not connect anything: the Researcher adds these to Sandcastles in its own lesson.

## Step 5: Link their Notion

Ask: "Have you duplicated the Content & Ads OS template into your Notion yet?" The link to the template is in `apps/notion.md`.

- **Yes:** follow "Linking Notion" in `.claude/agents/content-agent.md`.
- **No, or you cannot reach Notion:** leave `Linked: no` and carry on. Say: "Your agents will save their work in this folder for now. When you have the template, type: link my Notion."

## Step 6: Check the team and finish

1. Check the seven teammates from step 1. Start any that were held back. (One-agent app: nothing to check; in the summary below say "I do all seven jobs" in place of the team list.) Write `Team started` in `reference/config.md` as the Content Agent file says.
2. Write `Setup done: yes` in `reference/config.md`.
3. Give them this, in plain words:
   - who is on their team, by name, and that idle means waiting
   - where their two guides are, and what is listed under "Not yet known"
   - whether Notion is linked
   - **what comes later, one lesson at a time.** Do not do any of it now:

     | When | What | They type |
     |---|---|---|
     | Research lesson | Sandcastles | connect Sandcastles |
     | Editing lesson | ChatCut and Edits | connect ChatCut |
     | Posting lesson | Zernio | connect Zernio |
     | DM flow lesson | Boosend | connect Boosend |
     | Data lesson, after they have posted | the two data routines | set up my data |

   - the one thing to do next: paste a video that did well in their niche and type **script this**

## Never

- Check, list or ask about paid apps during setup. Each lesson does one.
- Set up a routine during setup.
- Overwrite a file they already filled in.
- Post, schedule, send a message or turn on a flow.
- Change anything in their accounts.
- Say a step worked without checking it.
