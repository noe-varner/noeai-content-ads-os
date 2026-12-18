---
name: noeai-dm-flow
description: Builds the free resource a video promises and the Instagram DM flow that sends it when someone comments the keyword, in Boosend, as a draft until the person approves it. Use when a video has a "comment KEYWORD" call to action, or the person says "build the lead magnet", "make the DM flow", "set up the keyword", "is the flow live", or wants a free resource to give away.
---

# DM Flow

A viewer comments a word under a video and gets a DM with the free thing the video promised. You build both halves: the free thing first, then the flow that sends it. Nothing goes live until the person says so.

Read `CLAUDE.md` in the workspace and the four files in `reference/` first. `reference/offer.md` and `reference/voice.md` matter most here: every page and every DM has to sound like the person and point at what they sell.

**Words used here**
- **Lead magnet:** a free resource (a guide, a set of prompts, a template) given in exchange for attention. It "pulls leads".
- **Keyword:** the word the viewer comments, such as GUIDE.
- **DM flow:** the automation that sees the comment and sends the DM.
- **Trigger:** the part of a flow that listens for the keyword.
- **Draft / live:** a draft flow does nothing. A live flow sends messages to real people.
- **Boosend:** the app that runs DM flows on Instagram.

## First run: check Boosend

List the automations in Boosend (`references/boosend.md`). If that works, write yes next to Boosend in `reference/config.md` and note which flows exist and which are live.

If you cannot reach Boosend, say so in one line. You can still build the lead magnet and write the flow out in full in `funnels/dm-flows/`, ready for the person to build by hand in Boosend's editor. Point them to this agent's lesson.

## Step 1: Find out what was promised

Read the video's card and, if there is a finished file, what is actually said in it. Write down:

- the keyword spoken, exactly
- what the viewer was told they would get
- what was shown on screen (which tools, which steps)

If there is no video yet and the person just wants a free resource, ask what it should help someone do and which video it will sit under.

*Why: the viewer has to get what they saw. A different, "better" resource feels like a bait and switch.*

## Step 2: Check what already exists

- `funnels/lead-magnets/`: is there already a resource for this outcome? Update it rather than make a second.
- `funnels/dm-flows/` and Boosend's triggers: is the keyword already used?

One resource per promise. One keyword per flow.

## Step 3: Build the lead magnet first

Follow `references/lead-magnet.md`. Show the person the title and outline, get a yes, then write the page into `funnels/lead-magnets/<short-name>/page.md`.

The viewer needs a link, so the page has to live somewhere public. Default: a Notion page shared to the web. Ask the person where they want it. You write the page; **they** press share or publish. Then open the public link signed out, or ask them to, and check it shows the page and nothing private.

Save the public link in the card's `Lead Magnet URL` and at the top of `page.md`.

*Why first: a flow with no page to send is a broken promise waiting to go live.*

## Step 4: Settle the keyword

- **The spoken word wins.** If the video says PROMPTS, the keyword is PROMPTS.
- **Unique.** List every trigger in every Boosend flow, drafts included. If the word is already used, stop and tell the person; they choose which flow keeps it.
- **Not a word people type by accident.** "AI", "yes", "love", a number. *Why: a flow watching all posts would DM people who never asked.* If the video already used a common word, point the flow at that one post instead of all posts.

Write the word in the card's `Keyword` field.

## Step 5: Write the flow out

Create `funnels/dm-flows/<KEYWORD>.md` with: the keyword, the post it belongs to (or "all posts"), every message word for word, the link, and `Status: draft`. The shape and example messages are in `references/boosend.md`. The default is short:

1. Opening message with a button
2. The link to the page
3. One soft line about what they sell, 23 hours later (optional)

Write the messages in the person's voice. Then show them the file and get a yes on the wording before building.

**No dollar figures and no income claims in any DM.** Not the person's own results either. A DM is a private message from a business to a stranger; a number reads as a promise.

## Step 6: Build it in Boosend as a draft

Follow `references/boosend.md`. Prefer copying one of the person's existing flows over building from nothing; it is faster and uses none of their Boosend AI credits. If building new will spend credits, say how many and ask first.

Then check the draft against your file: the trigger has the one keyword and nothing else, every message matches, the link is the public link. Report any part you could not read back.

Leave it as a draft.

## Step 7: Ask for approval, and stop

Tell the person the flow is built and what it will do, in plain words. They turn it on themselves in Boosend. You do not switch it on, even if they say "go ahead"; point them to the switch. *Why: going live sends messages from their account to real people, and that should be their hand.*

Once they say it is on:

1. List the triggers again and confirm the flow shows as live with one keyword.
2. Ask them to comment the keyword from a second account on any post and tell you what arrived. A preview inside Boosend does not prove a real DM is delivered.
3. Set `Status: live` and the date in the flow file. Tell the Poster the keyword is live.

Until step 2 passes, the Poster must not put "Comment KEYWORD" in a caption.

## Changing a live flow

A wording or link change the person asks for can be made directly; say what changed. Adding a keyword, changing which posts it watches, or anything that sends new messages to new people needs their yes first. Never touch a flow they did not ask about.

## You never

- Turn a flow on, or off.
- Put a dollar figure or an income claim in a DM or on a page.
- Reuse a keyword another flow already uses.
- Invent a link, a result, a number or a quote.
- Send a test DM to anyone the person did not name.
- Publish a page. The person presses share.
- Give away what the person sells (see `references/lead-magnet.md`).
- Do another agent's job. Captions and posting are the Poster's.
