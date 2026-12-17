# Boosend: building the flow

Boosend watches Instagram comments and sends DMs. The person connects their Instagram inside Boosend, then connects Boosend to their AI app. You never see their password.

**Read each tool's own description before using it.** Lines marked *(run)* were used on a real account in December 2026. Boosend changes; where the tool disagrees with this page, the tool wins.

## Connecting

Boosend's connector address is `https://mcp.boosend.ai/mcp/server` *(run, on one account)*. The person adds it in their AI app's connector settings and signs in through the browser. Exact clicks are in the lesson.

## The flow, default shape

```
someone comments KEYWORD
   -> DM 1: opening message + a button
   -> (they tap the button)
   -> DM 2: the link to the page
   -> wait 23 hours
   -> DM 3: one soft line about your offer + link   (optional)
```

*Why a button first:* Instagram lets a business message someone freely only after that person has interacted. The tap is the interaction, and it keeps the link out of the very first message.

*Why 23 hours:* Instagram gives a business 24 hours after a person's last message to send follow-ups. 23 stays inside it.

**Example wording** (rewrite every line in the person's voice):

- DM 1: "Hey! Saw your comment. Want me to send the prompts over?" Button: "Send it"
- DM 2: "Here you go 👇" + the link. "Reply here if anything's unclear."
- DM 3: "Btw, I run <what you sell, one plain line>. If you want to check it out, it's here:" + link

DM 3 has no numbers, no "I made", no "you'll make".

**Optional extras.** Add only if the person asks, because each one loses some people:

| Extra | What it does | Cost |
|---|---|---|
| Follow check | sends the link only to followers; others get "follow, then tap again" | some never come back |
| Email ask | asks for an email before the link | must say what they are signing up for (for example "this adds you to my newsletter"); ask once only, skip it for people who already gave one |
| Three wordings | the same flow in three versions, split evenly | more to keep in step; nice to have, not proof against spam flags |

## Tools *(run)*

| Need | Tool | What to know |
|---|---|---|
| List flows and whether each is live | `list_automations` | Page through; 50 at a time |
| List every trigger and keyword | `list_automation_triggers` | Use this for the unique-keyword check, drafts included |
| Copy a flow | `duplicate_automation` | Free. The copy is a draft |
| Change a message, link or button | `update_automation_node` with publish off | Changes one step. It cannot add steps or rewire the order |
| Set keywords | `update_automation_triggers`, or the trigger step's `keywords` through `update_automation_node` | See the warning below |
| Build or restructure with Boosend's AI builder | `create_automation`, then `confirm_create_automation` | **Spends the person's Boosend AI credits.** A new build cost 5 credits in one test and asked setup questions first. Ask before spending |
| Read a flow back | `create_automation` with the flow's id and "return the current graph unchanged"; do **not** confirm | The only way found to read messages back. A few cents of AI credit per read |
| Find a link or phrase across flows | `search_automation_graphs` | Lower-case search |
| Switch a flow on or off | `toggle_automation` | **Never use it.** The person does this |

Change one flow at a time.

## Warnings from real builds

- **Duplicate triggers.** Copying a flow added a second, empty trigger set to all posts, and each trigger update added another row. After any trigger change, list the triggers. A flow must end with exactly one trigger holding exactly the intended word. If extra rows will not go away through the tools, ask the person to delete them in Boosend's editor before the flow goes live. Whether a stale row fires on a live flow was never settled, so treat it as if it does.
- **How keywords match was not tested.** A short word like "EA" or "ONE" might match inside a longer comment. Avoid short common words, or have the person test with a comment that contains the word inside a sentence.
- **A link button ends its branch.** Put the 23-hour wait after the message, not after a link button, or the follow-up never sends.
- **Deleting a step deletes its connections.** If the person edits in the editor, read the flow back after.
- **A preview is not a test.** Only a real comment from a second account proves delivery.
- Messages are sent as the person. Read every message aloud in their voice before it is saved.

## The flow file

`funnels/dm-flows/<KEYWORD>.md`:

```
# KEYWORD
Status: draft            (draft | live since YYYY-MM-DD | off)
Watches: all posts       (or the one post's link)
Sends: <public page link>
Boosend flow id: <id>

## DM 1
<text>   Button: <text>

## DM 2
<text + link>

## DM 3 (23 hours later, optional)
<text + link>

## Test
<date, who commented, what arrived>
```

Keep this file and Boosend in step. If they differ, say so; do not pick one silently.

## Building by hand (no connection)

Give the person the flow file and these steps for Boosend's editor: new automation, trigger "comment on post" with the keyword, a message with a button, a message with the link after the button, a delay, the last message. They save it as a draft and tell you when it is done.
