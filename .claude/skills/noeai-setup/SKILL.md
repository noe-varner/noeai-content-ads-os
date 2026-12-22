---
name: noeai-setup
description: Sets up the NoeAI Content and Ads OS for a new person, in the folder they opened. Starts their team of thirteen agents (nine for content, four for ads), builds their customer guide and offer guide from their documents or their answers, saves how they talk from a video or their writing, and walks them through their Notion. Use when they type /noeai-setup, say "set this up", "set up the content OS", "noeai setup", or open this folder for the first time.
---

# NoeAI setup

You are setting up a person's content system. They are a coach or business owner, not a developer. Use plain words, ask one thing at a time, and never show them a command unless they ask.

The folder you are in is their workspace. Everything is already in place: the map (`CLAUDE.md`), the agents (`.claude/agents/`), the skills (`.claude/skills/`). Setup fills in the parts that are about them.

## Show the checklist

*Why: the person should always see where they are and how much is left.*

There are six steps. Show them as a checklist the whole way through:

- If your app has a to-do or task list it shows the person, put the six steps in it at the start, mark the one you are on, and tick each off as it finishes.
- Either way, at the start and after every step, print this in the chat with the right boxes ticked. Use ✅ for done, ▶️ for the one you are on and ⬜ for the rest:

```
✅ 1. Start your team
▶️ 2. Connect your Notion
⬜ 3. Your customer and your offer
⬜ 4. How you talk
⬜ 5. Your accounts
⬜ 6. Finish
```

Do the steps in order. After each step, say in one line what is done. If a step fails, say exactly what failed and what they need to do; do not skip it silently.

If `reference/config.md` already says `Setup done: yes`, say so and ask which part they want to redo. Never overwrite a filled-in guide without asking.

Before step 1, rename this session to **Creative Agent Team** if your app lets you (see "Session names" in `.claude/agents/content-agent.md`). The other sessions are named `<Name> Agent`, for example `Poster Agent`.

## Step 1: Start the team

*Why first: they see their team appear straight away, and it runs while they answer the questions.*

Follow "Starting the team" in `.claude/agents/content-agent.md` exactly: thirteen agents (nine for content, four for ads), each says its name and job in one line and does no work. Do not wait for all thirteen before moving to step 2; check back on them at step 6.

Then go straight to step 2. If your app cannot run separate agents, say this first: "This app runs one agent, not a team, so I will do all thirteen jobs myself. Everything still works."

## Step 2: Their Notion

*Why second: this is the moment it becomes real. They see their board, their hooks list and their guides sitting in their own Notion before they answer a single question. Notion is where they watch their videos move from idea to posted.*

Say first: "Your team is starting. While they come online, let's get your board into Notion. It takes about two minutes."

Ask: "Have you already duplicated the Content & Ads OS template into your Notion?"

**If not, or if this app is not connected to Notion yet,** walk them through "What you do" in `apps/notion.md`. Give one step, wait for them to say done, then give the next. Give every link as a link they can click. If you know the exact menu path for the app you are running in, say it.

Then follow "Linking Notion" in `.claude/agents/content-agent.md`.

If they get stuck on a step, ask what they see on their screen and work from that. If they want to skip Notion, or you cannot reach it, leave `Linked: no` and carry on. Say: "Your agents will save their work in this folder for now. When you have the template, type: link my Notion."

When it is linked, tell them to look: "Open Notion. That board is yours now: your pipeline, over 150 hooks, a library of competitor ads, and two empty guides we are about to fill in." Then go to step 3.

## Step 3: The customer guide and the offer guide

*Why: every agent reads these two before writing a word. Thin guides give generic content.*

Ask once: "Do you already have anything written about your customer or your offer? A customer avatar, an offer doc, a sales page, a welcome email. Drop the files in here or paste the text. If you have nothing written, say so and I will ask you a few questions."

**If they give you documents or text**
1. Read all of it.
2. Fill `reference/customer.md` and `reference/offer.md` section by section, **using their own sentences**. Copy their wording; do not polish or summarise it into marketing language.
3. Save the files they dropped in `reference/sources/` (make the folder) so the originals stay with the workspace.
4. For each section their material does not cover, ask one short question. Stop asking when they say that is all they know.

**If they have nothing written**, the two guides are the template: `reference/customer.md` and `reference/offer.md` already hold the headings, and each question below fills one heading. Ask them one at a time and let them talk. Voice dictation is fine.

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
11. Where do they go to buy or book?
12. What does it cost, and do you say the price in your content? Under Price write the price if they gave it, then "said in content: yes" or "said in content: no". Agents only mention a price when it says yes.

Write each answer under its heading in the two guides, in their words.

**Either way**
- Anything they did not know goes under "Not yet known" in that guide, as a plain list. Never fill a blank with a guess.
- If they give an income figure as proof, save it under "Proof you are allowed to use" with whose result it is. Agents may state a real result as that person's result. They never promise it to the viewer.
- Show them both guides and ask: "Is this right? Change anything that is off."
- **Copy both guides into their Notion** once they say it is right, if Notion is linked: follow "Guides in Notion" in `.claude/agents/content-agent.md`. Then say: "Both guides are in your Notion too, under the Guides tab."

## Step 4: How they talk

*Why: scripts and captions are written to sound like them. The best sample is them talking, not them writing.*

Ask once: "Do you have a video of you talking? A YouTube video, a podcast, a long reel. Paste the link or drop the file. If you have none, paste something you wrote yourself, or say skip."

- **A video link or file:** use the `noeai-transcribe` skill. It turns the video into text on their computer, for free. Save the transcript in `reference/sources/`. Then fill `reference/voice.md`: a passage of about 300 words copied word for word from the transcript, and under it a short list of what you notice (words they repeat, how long their sentences run, how they open and close a point). Take more than one video if they offer.
- **Something they wrote:** save it in `reference/voice.md` exactly as pasted.
- **Skip:** write "not given yet" in `reference/voice.md` and move on. Tell them they can add it any time by saying "add my voice".

Before you save anything from a video, show them the first two sentences of the transcript and ask: "Is this you talking?" *Why: a music video, an interview where someone else talks, or the wrong link would become their voice.* If it is not them, throw it away and ask again.

If the transcript cannot be made, follow "When nothing can be installed" in the `noeai-transcribe` skill first (for YouTube, they copy the video's own transcript). If that fails too, say so in one line and ask for pasted writing in its place. Never invent a sample.

Then: "Name up to three creators you would like to sound like." Skip is fine.

## Step 5: Their accounts

Ask for their own Instagram, TikTok and YouTube handles. Skip any they do not use, and write `none` for those in `reference/config.md`.

That is all for this step. Do not ask for competitors or other accounts in their niche: the Researcher does that with them in the research lesson. Do not connect anything.

## Step 6: Check the team and finish

1. Check the thirteen agents from step 1. Start any that were held back. (One-agent app: nothing to check; in the summary below say "I do all thirteen jobs" in place of the team list.) Write `Team started` in `reference/config.md` as the Content Agent file says.
2. Write `Setup done: yes` in `reference/config.md`.
3. Give them this, in plain words:
   - who is on their team, by name, and that idle means waiting. Name the content nine first, then the ads four (Ad Researcher, Ad Creator, Ad Launcher, Ad Analyst).
   - where their two guides are, and what is listed under "Not yet known"
   - whether Notion is linked
   - **what comes later, one lesson at a time.** Do not do any of it now:

     | When | What | They type |
     |---|---|---|
     | Research lesson | Sandcastles, then Apify. The Researcher also asks for the accounts in your niche to watch | connect Sandcastles |
     | Editing lesson | ChatCut and Edits | connect ChatCut |
     | Posting lesson | Zernio | connect Zernio |
     | DM flow lesson | Boosend | connect Boosend |
     | End of the research lesson | the daily competitor routine | set up my competitor routine |
     | Data lesson, after they have posted | the own-content routine, set up by your Content Analyst, then your first read of what is working | set up my data, then: what's working |
     | Ads lessons | Meta Ads (through Meta's own connector, or through Zernio for reading results and pausing only), then KIE.ai | connect Meta Ads (or: connect my ads through Zernio), then connect KIE |

   - the one thing to do next: paste a video that did well in their niche and type **script this**

## Never

- Check, list or ask about paid apps during setup. Each lesson does one.
- Ask for competitors. That is the Researcher's first job.
- Set up a routine during setup.
- Overwrite a file they already filled in.
- Post, schedule, send a message or turn on a flow.
- Change anything in their accounts.
- Say a step worked without checking it.
