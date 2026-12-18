# Reading the three lists

The hooks come from three lists inside the person's "Content & Ads OS" database in Notion. Their ids are in `reference/config.md` under "Notion". Use whatever Notion connection the person's AI app has.

## Before the first search of a session

1. Check `reference/config.md`: `Linked: yes`, and an id next to the list you want. No id means skip that list.
2. **Read the list's fields from Notion before you filter.** Field names below are what the template ships with. The person may have renamed or removed one, and an older copy of the template may not have every list. Notion is right, this file is not. *Why: a filter on a field that does not exist returns nothing, and "nothing" then looks like "no hooks worked".*
3. If a field you need is missing, do not add it. Use the fallback in the table and tell the person in one line which field was missing.
4. Read only. The one write this skill ever makes is the `Used` tick on a Viral Hooks row the person picked.

## My Content (their own videos)

In Notion this list shows on a tab called "My Content Data".

| Field | What it is | Used for |
|---|---|---|
| Title | The video's title | Naming the hook's source. A title starting "EXAMPLE:" is a course sample, never the person's own |
| URL | Link to the video | The `From:` line |
| Format | One of the twelve formats | A hint for fit. Judge the hook itself too: a label can be wrong |
| Spoken Hook | The first line said, word for word | The source hook. A row without it cannot be used |
| Text Hook | The words on screen at the start | The `Text hook:` line |
| Hook Framework | The spoken hook with blanks | The `Pattern:` line |
| Hook Type | The kind of hook (Question, How-To, Contrarian and so on) | Telling angles apart, so the three options differ |
| Visual Hook | What is on screen in the first second | The `Visual:` line |
| Views | Total views | The 1,000 view floor, and the numbers line |
| Skip Rate % | Share of viewers who swiped away in the first seconds | The ranking. Lower is better |
| Hook Rate % | 100 minus Skip Rate % | Only if Skip Rate % is missing: a hook rate over 50 is the same as a skip rate under 50 |
| Outlier Score | Views divided by their normal views | The fallback ranking when there is no skip rate |
| Date Posted | When it went up | The numbers line |

**The rows that count:** Spoken Hook filled, Skip Rate % filled and under 50, Views 1,000 or more. Order by Skip Rate % from lowest, then Views from highest.

**An empty Skip Rate % means "not measured", not zero.** Leave those rows out of the skip-rate ranking. If the whole column is empty (skip rate comes from Zernio or is typed in by the person, so a new workspace often has none), rank on Outlier Score, then Views, and say: "None of your videos has a skip rate recorded yet, so these are ranked on views."

**Spoken Hook empty on every row:** the videos have not been broken down yet. Say that a breakdown fills those fields (the `noeai-analyze-content` skill does it), and carry on with the other two sources.

**The list is empty or the person is new:** skip this section and say so in one line. Do not treat the course's "EXAMPLE:" rows as theirs.

## Viral Hooks

Hooks collected from recent videos that did far better than normal for their creator. The list ships with over 150 rows.

Read its fields at run time and map them by what they hold. Expect roughly these:

| Holds | Likely field name | Used for |
|---|---|---|
| The hook as it was said | Original Hook | The source hook |
| The hook with blanks | Hook (the row's title) | The `Pattern:` line |
| The words on screen | Text Hook | The `Text hook:` line |
| The pattern filled in for another niche | Example | Showing the person how a pattern travels. It is an illustration, not a source with numbers |
| The kind of hook | Type | Telling angles apart |
| The format it suits | Best For | The fit filter |
| Who made the video, and the link | Creator, Source Video | The `From:` line |
| Views and outlier score | Views, Outlier Score | The numbers line |
| Whether the person has used it | Used | Skip rows already ticked, unless they ask to see them. Tick it when they pick one |

**The rows that count:** the format it suits matches this video's format, and `Used` is not ticked. Order by fit, then outlier score, then views.

There is no skip rate here. Nobody outside an account can see its skip rate, so these hooks are proven by views against the creator's normal, not by how many people stayed. Say "views and outlier score" on the numbers line and never write a skip rate for them.

If a row has only a pattern and no original wording, show the pattern and say "pattern only, original wording not recorded".

## Competitor Outliers

Videos from the creators listed in `reference/config.md` under "Competitors" that did well.

| Field | Used for |
|---|---|
| Title, URL, Creator | The `From:` line |
| Format | The fit filter |
| Spoken Hook, Text Hook, Hook Framework, Hook Type, Visual Hook | Same as My Content |
| Views, Outlier Score, Date Posted | The numbers line |
| Why It Worked | Read it. If it starts "income claim: do not copy the promise", leave the hook out or show only its shape |

**The rows that count:** Spoken Hook filled and Format matches. Order by fit, then Outlier Score from highest, then Views. An outlier score of 3 or more means the video did three times that creator's normal; prefer those.

No skip rate here either, for the same reason.

Show at most two hooks from any one creator. *Why: five hooks from one account is one person's style, not five tested ideas.*

## With no Notion, or nothing usable in it

Open `.claude/skills/noeai-shortform-scripter/hooks.md`. It groups patterns by format, each with a posted example and its views.

1. Go to this video's format. Take the patterns there.
2. Show them under one heading, "Built-in patterns", in the same layout as a source hook. The numbers line is the view count in that file; a pattern marked "new" or "pattern only" has no numbers, and you say so.
3. Then do step 4 of the skill as normal: three different hooks for this video.

Say once that linking Notion and running the Researcher will replace these with hooks from the person's own data and their own competitors.
