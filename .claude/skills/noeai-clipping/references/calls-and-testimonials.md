# Calls with questions, and testimonials

Two kinds of recording with other people in them. Both follow the main steps in `SKILL.md`; this file is what changes.

## Group calls, coaching calls and webinar Q&A: one clip per question

**Why per question:** an answer is already a complete thought with its own setup, so it stands alone far more often than a slice from the middle of a talk does.

1. **List every question** in the transcript, with its time. Write who asked only if you know; the transcript does not say who is speaking.
2. **For each question, find where the person's answer starts and where it lands.** Drop the tangents between. An answer is often two or three ranges joined.
3. **Decide how the clip opens.** In this order:
   - The person repeating or rephrasing the question themselves ("So the question is, how do I..."). Best, because nobody else is in the clip.
   - The first line of their answer that makes sense with nothing before it.
   - The attendee's own voice asking, only if the answer in step 2 of `SKILL.md` was yes for that attendee.

   If none of these works, the question can be the text hook instead, in the viewer's words. Say so on the candidate.
4. **Check and score each answer** like any other candidate (`scoring.md`).
5. **Label them Q1, Q2, Q3 in the order the questions were asked**, so Q4 is the fourth question on the call, and keep the labels for the whole job. Show the list sorted by score, with the label on every row. The person will refer to clips by these labels ("I like Q4, Q5 and Q6", or just "clips 4, 5 and 6"). A question that failed a check keeps its number and is listed at the bottom; never renumber to close the gap. *Why: a label that follows the call can be checked against the recording, and one that never moves means the same clip an hour later.*

The talk before the questions is clipped the normal way (step 5 of `SKILL.md`).

### Look before you promise

Many call recorders capture the shared screen and not the host's camera. Do step 4 of `SKILL.md` (the frames) before scoring, and pull one frame from the middle of every candidate before you show the list. A clip where the person's face is never on screen is still a candidate, but say plainly that it is a screen with their voice over it. For next time, tell them once that recording their camera as a separate file fixes this.

### The Heads up line on a call

Every candidate answers four questions. Check the frames, not only the words.

| Question | Look for | What happens |
|---|---|---|
| Is someone else the main speaker? | An attendee talks for most of the clip | Flag it. The person decides. Never quietly cut around it |
| Is anyone else seen, heard or named? | Video tiles, the list of attendees, the chat, a name said out loud | Needs their yes. Otherwise tell the Editor in `notes.md` exactly what to cover or cut (the face at top right, the name said at 0:14), or drop the range |
| Is a private screen showing? | Someone's messages, revenue or payment screens, emails, ad accounts | Tell the Editor what to cover. If it cannot be covered, drop the range |
| Is a number said out loud? | Revenue, prices, results | Note whose number it is and whether it was real or a guess |

Previews in `clips/` still show all of this, which is fine: they stay on the person's computer. Nothing that shows another person leaves that folder until the answer is yes.

**The Heads up line belongs to one exact range.** When a clip's in or out moves later (a review note such as "add the question" or "start earlier"), answer the four questions again for the new range before cutting it: `review-page.md`, section 5b. A call's review page is made on the person's computer unless they ask for the online one (`review-page.md`, section 1).

## Testimonials

A testimonial is a customer saying, in their own words, what changed for them. It is social proof: evidence from someone other than the person that what they sell works. People use it in posts and in ads. You find them when the person asks ("find testimonials in this call", "pull the testimonials", "find the wins in this call", "find social proof in this call") or when you hear one while clipping. It is the same command and the same steps as clipping; label them T1, T2, T3.

### Find them

Read the transcript for a customer describing what they did, what changed, what helped, or why they stayed. Phrases worth searching with `clip.py find`: "helped me", "I followed", "before I joined", "since we started", "I went from". Then read what is around each hit.

Leave out:
- the person describing their own results (that is a normal clip, not a testimonial)
- polite sign-offs ("thanks, this was great")
- talk about collecting testimonials

### Rate each one

Not the 100-point score. Three levels, each with its reason:

| Level | Means |
|---|---|
| **High** | A specific result with a clear cause ("I followed the three steps and booked four calls that week"), or strong praise nobody asked for |
| **Medium** | Real, but short or indirect |
| **Low** | Thin: you need the host's question to understand it |

A testimonial should make sense heard without the question before it. If it does not, include the question (when that is the person's own voice) or rate it Low.

For each, write down: who said it (mark it "not sure" if you are not), the exact words, the in and out, the level, and what result they credit and to what. Keep the time it took and anything that qualifies it inside the cut. Never join two sentences so that a customer seems to say something they did not.

### Permission, every time

**Every testimonial needs that customer's own yes before it is used anywhere**, and the yes is for a specific use. Being on the call is not a yes. Agreeing to a post is not agreeing to an ad.

1. In `candidates.md`, each testimonial gets a line: `Permission: needed` and the use it is needed for.
2. Tell the person plainly, by name: "Before any of these is used, [name] has to say yes. Want a short message you can send them?" If they want one, write it in their voice (`reference/voice.md`): what the clip is, where it would be used, and that saying no is fine. The person sends it. You never contact anyone.
3. You may cut a **preview** into the recording's `clips/` folder so the person can watch it and show it to the customer. Testimonials still waiting for a yes may go on a review page only as a file on the person's computer (`review-page.md`, section 6), never on the online one.
4. **No video folder and no card until the person tells you the customer said yes.** Then write `Permission: yes, [date], for [use], as told by [the person]` in `candidates.md`, and carry on with steps 9 and 10 of `SKILL.md`. *Why: a card in the pipeline looks ready to everyone downstream. Keeping it out until the yes means nothing can be posted by mistake.*
5. If the customer says no, write that down and leave the preview out of every list from then on.

### Where a testimonial goes

A testimonial is a proof clip (`scoring.md`). It usually does more with people who already know the person than as a post for strangers.

- **As a post:** it goes through the content pipeline like any clip, after the yes.
- **As an ad:** that is the ads team's job, and organic and ads are kept separate. Tell the person the file's location and that the **Ad Creator** takes it from there. Do not write to the Ad Pipeline. The customer's yes has to cover ads.

Whatever the use: the result is told as that customer's result. Never cut or caption it so it reads as what any buyer will get.

**Never attach an income claim to a testimonial.** Not in the cut, not in a text hook, not in a title, not in the note to the Ad Creator. "Sam made 10k with this" is Sam's story only if Sam said it, with how long it took and what Sam already had, kept inside the cut. "You can make 10k too" is a promise, and it is never written.
