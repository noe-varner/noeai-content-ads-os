# The breakdown: fields and lists

A breakdown is the same set of fields for every video. Fill each one only from evidence: the transcript, the caption, the words on screen and the opening frames. If the evidence for a field is missing, leave the field empty and say why in Analysis Note.

Field names below are the exact names in the person's Notion lists.

## The fields

| Field | What goes in | Where it comes from |
|---|---|---|
| **Text Hook** | The title or hook words on screen in the first three seconds, exactly as written. Not captions that only repeat what is being said. Not text that belongs to someone else's clip inside the video (put that in Analysis Note). Empty if there is none | On-screen text and the opening frames |
| **Spoken Hook** | The opening line or lines said out loud, word for word, in the original language. Usually one to three sentences: everything said before the video starts delivering on its promise | The start of the transcript |
| **Hook Framework** | The spoken hook with its topic words swapped for blanks, so the same sentence can be reused for another topic. Rules below | The spoken hook |
| **Hook Type** | One choice from the Hook Type list below | The spoken hook only |
| **Visual Hook** | One or two sentences on what is on screen in the first three seconds: who or what is in the shot, how it is framed, what moves, where the text sits | The opening frames only |
| **Format** | One choice from the Format list below | The whole video, judged by how it opens |
| **Topic** | Two to four words naming the subject, in words the person's customer would use | Transcript and caption |
| **Seed** | The one-line premise: what the viewer should do or understand after watching, in one sentence | Transcript |
| **CTA Type** | One choice from the CTA list below. A CTA (call to action) is what the video asks the viewer to do next | The end of the transcript and the caption |
| **CTA Keyword** | The word viewers are told to comment, in capitals. Only when CTA Type is Comment Keyword | Transcript and caption |
| **Script** (on My Content) / **Transcript** (on Competitor Outliers) | Everything said, word for word and in full. One field, two names: see "Where the full script goes" below | Apify, the `noeai-transcribe` skill, or pasted by the person |
| **Caption** | The post's caption, in full | Apify or pasted |
| **Duration (s)** | Length in seconds | Apify. Empty if unknown |
| **Analysis Note** | Anything a reader needs to trust the row: whose words the hook is when it is not the account owner's, which fields are empty and why, any close call between two choices, where the transcript came from if not Apify. A row that was sent to Apify starts with its Sent line, "Sent to Apify on YYYY-MM-DD, run <id>": the record of what was paid for, never deleted (SKILL.md, "Keeping count"). A row with no script gives the reason next: "No script: the reel has no speech" or "No script: Apify could not read it on <date>" | You |
| **Analyzed** | Today's date. Set it only when the breakdown is finished. An empty Analyzed means "not broken down yet" | You |

For a competitor's video, **Why It Worked** takes one or two sentences drawn only from the breakdown and the numbers ("score of 6 on a how-to with the result shown in the first second"). Start it with "income claim: do not copy the promise" when the hook promises the viewer money. Never write a guess about the creator's intent.

## Where the full script goes

The full words said in a video go in one text field. It has a different name on each list:

| List | The field is named |
|---|---|
| My Content | **Script** |
| Competitor Outliers | **Transcript** |

1. Before the first write of a session, read the list's fields. Use whichever of Script or Transcript the list has. *Why: a person's copy of the template may have either name, and Notion does not warn you when you write to a field that is not there.*
2. If the list has neither, do not drop the words: put them in the row's page body under a heading "Script" and say so in Analysis Note.
3. A text field holds about 2,000 characters in one piece. A long script goes into the same field as several pieces of up to 2,000 characters each. Never cut it short.
4. After writing a row, read it back. If there was a transcript and the script field is empty, write it again once. If it is still empty, say so in your report and in Analysis Note.
5. A row with no script says why in Analysis Note, right after the Sent line if it has one.

## Hook Framework rules

The framework is a fill-in-the-blank copy of the spoken hook.

1. Start from the exact spoken hook.
2. Replace only the words that are about this video's topic with `[X]`, `[Y]`, `[Z]`, `[W]`, in the order they appear. Use one to four blanks. The same thing mentioned twice gets the same blank.
3. Keep every other word, the sentence order and the punctuation exactly as said. Do not shorten, tidy or reword.
4. Test it: putting the original words back into the blanks must give the spoken hook back, word for word.
5. Write the blanks' original words in Analysis Note, like `X = Notion, Y = three hours`.
6. If nothing reusable is left (the hook is one word, or music, or the whole sentence would be a single blank), leave Hook Framework empty and say so in the note.

Example. Spoken hook: "Stop posting every day. It is the reason your account is not growing." Framework: "Stop [X]. It is the reason your [Y] is not [Z]." X = posting every day, Y = account, Z = growing.

*Why blanks and not a rewrite: the value of a proven hook is its exact wording. A paraphrase is a new, untested hook.*

## Hook Type (pick one)

Judge the opening line only, not the rest of the video. If two fit, pick the one that describes the first sentence and name the other in Analysis Note.

| Choice | The hook... |
|---|---|
| Contrarian | says the opposite of what most people in the niche believe |
| Secret Reveal | promises something few people know or that has been kept quiet |
| How-To | promises to show how to do one specific thing |
| Question | asks the viewer a question they want the answer to |
| List | announces a number of things ("three tools", "five mistakes") |
| Negative | opens on a warning, a mistake or something to stop doing |
| Problem | names a pain the viewer has right now |
| Case Study | opens on a specific result someone got and promises how it happened |
| Personal | opens on the creator's own story or a moment from their life |
| Authority | opens on why the speaker should be believed: experience, credentials or proof |
| Comparison | sets two things side by side |
| Ranking | promises to rank or rate a set of things |

## Format (pick one)

Judge by what the video opens from. A video that starts on someone else's clip is a reaction even if the rest teaches steps.

| Choice | The video... |
|---|---|
| tutorial | walks through the steps to do one thing |
| listicle | gives several separate items that could be in any order |
| breakdown-explainer | explains how or why one topic, idea or event works |
| comparison | puts two or three options against each other |
| ranking-tier-list | puts a set of options in order or grades them |
| problem-solution | names a problem, then gives the fix |
| case-study | takes one real example of a result apart |
| reaction | opens on someone else's video or post and responds to it |
| hot take | argues one strong opinion, with little teaching |
| personal-update | shares news from the creator's own life or business |
| challenge | sets a goal and shows the attempt |
| skit-humor | is an acted or comedic scene |

## CTA Type (pick one)

| Choice | The video asks the viewer to... |
|---|---|
| Comment Keyword | comment a specific word to get something |
| Follow | follow the account |
| Link in Bio | go to the link on the profile |
| Save | save the video |
| Share | send it to someone |
| Question | answer a question in the comments |
| None | nothing. The video and caption were read and there is no ask |

Leave CTA Type empty (not None) when the transcript or caption could not be read.

## The lists are closed

Hook Type, Format and CTA Type are dropdowns in Notion. Before the first write of a session, read the list's fields and their choices. Write only a choice that is already in the dropdown, spelled exactly as it is there. If the best fit is not in the dropdown, leave the field empty and name your pick in Analysis Note. Never add, rename or delete a choice. *Why: a new choice typed by an agent splits the person's data into near-duplicates they then have to clean up.*

## Numbers (the person's own videos only)

These are fields on **My Content**. Fill what a source gives and leave the rest empty. Never write a zero for a number you do not have.

| Field | Source |
|---|---|
| Views, Likes, Comments | The own-content routine fills these from Zernio (the Researcher from Sandcastles, before the routine is on). Do not change them here unless the person gives you newer numbers |
| Outlier Score | The video's views against the person's normal over their last 30 videos on that platform. 1.0 is a normal video for them; 3.0 or more is a strong video. The own-content routine works it out (step 3b of `routines/own-content.md`). Leave it empty here; never guess it |
| Reach, Shares, Saves, Engagement Rate %, Avg Watch Time (s) | Zernio, if it is connected and returns them. Otherwise what the person reads out from the app's insights screen |
| Skip Rate % | The share of viewers who swiped away in the first seconds. Zernio returned it for reels on its older version and may not now; if it is missing, the person can read it from the reel's insights in the Instagram app |
| Hook Rate % | 100 minus Skip Rate %. Empty when Skip Rate % is empty. Never work it out from anything else |
| Follows, and profile visits or bio link taps if the list has fields for them | Only from the person. Instagram shows these inside its own app and gives them to no connected app, Zernio included. Never fill one, and never write a zero |
| Trial Reel | Do not touch. The Trial Reels agent ticks it |

Reading Zernio: use the tool that returns one post's numbers and read that tool's own description first, because Zernio has changed field names between versions (see `noeai-shortform-poster`, `references/zernio.md`). Match a Zernio post to a row by the video's id inside the post's link (SKILL.md, step 2), never by the whole link. If a watch time comes back in milliseconds, divide by 1,000.

A competitor's Views, Likes, Comments and Outlier Score come from Sandcastles through the Researcher. This skill does not change them.
