# The two Notion lists the Researcher writes to

The person's Content & Ads OS database has four lists. The Researcher writes to two of them: My Content and Competitor Outliers. In Notion the My Content list shows on a tab called "My Content Data".

Both lists live in the person's Content & Ads OS database in Notion. Their ids are in `reference/config.md` under "Notion". Never hardcode an id, and never write to a list you found by guessing.

Use whatever Notion connection the person's AI app has. Before the first write of a session, read the list's fields from Notion and check the names below still match. If a field is missing or renamed, stop and tell the person which one. Do not add fields, rename fields or add new choices to a dropdown.

## Write rules

1. **The URL is the key.** Look the URL up in the list before every write. Notion does not merge rows for you, so skipping the lookup makes duplicates.
2. **New video: add a row.** Fill what you have and leave the rest empty.
3. **Video already there: refresh numbers only.** Views, Outlier Score, and for My Content also Likes and Comments. Leave every text field as it is. Never write an empty value over a filled one; the person may have typed it in.
4. **Empty means empty.** No zero, no "n/a", no guess.
5. **Read one row back** after the first write of a session to prove it landed.
6. A text field holds about 2,000 characters. Hooks never get near it; if something does, cut it and say so.

## My Content (the person's own videos)

| Field | Type | What goes in |
|---|---|---|
| Title | title | The first line of the video's `title` from Sandcastles, cut to about 80 characters. On Instagram that `title` is the whole caption, so take the first line only |
| URL | link | `platform_url`: the link to the video on Instagram, TikTok or YouTube |
| Platform | choice | Instagram, TikTok or YouTube (see below) |
| Date Posted | date | `published_at`, the date only |
| Views | number | `view_count` |
| Outlier Score | number | `outlier_score`, one decimal |
| Likes | number | `like_count` from `get_video_details` |
| Comments | number | `comment_count` from `get_video_details` |
| Shares | number | Leave empty. Not public |
| Saves | number | Leave empty. Not public |
| Topic | text | Only when the video has been analyzed |
| Spoken Hook | text | Only when analyzed: the first line said, word for word |
| Text Hook | text | Only when the analysis gives the words on screen at the start |
| Format | choice | Only when analyzed (see below) |
| Trial Reel | checkbox | Do not touch. Sandcastles cannot tell a trial reel from a normal one; the Trial Reels agent ticks this |

## Competitor Outliers

| Field | Type | What goes in |
|---|---|---|
| Title | title | The first line of the video's `title` from Sandcastles, cut to about 80 characters. On Instagram that `title` is the whole caption, so take the first line only |
| URL | link | `platform_url` |
| Creator | text | The account's handle with an @ |
| Platform | choice | Instagram, TikTok or YouTube |
| Date Posted | date | `published_at`, the date only |
| Views | number | `view_count` |
| Outlier Score | number | `outlier_score`, one decimal |
| Topic | text | Only when analyzed |
| Spoken Hook | text | Only when analyzed, word for word, in the original language |
| Text Hook | text | Only when the analysis gives it |
| Visual Hook | text | Only when the analysis describes the opening shot |
| Format | choice | Only when analyzed (see below) |
| Why It Worked | text | One or two sentences, only from what the analysis and the numbers show. Start it with "income claim: do not copy the promise" when rule 6 of the skill applies. Empty when the video is not analyzed |
| Used | checkbox | Do not touch. The Ideator ticks it when an idea is built from the video |

Engagement has no field in either list. It goes in the weekly research file.

## Platform

| Sandcastles says | Choose |
|---|---|
| `instagram` | Instagram |
| `tiktok` | TikTok |
| `youtube-shorts` | YouTube |

LinkedIn is a choice in the list but Sandcastles does not cover it. The person adds those rows by hand.

## Format

The list has twelve choices. Sandcastles names more formats than that. Use this table, and leave Format empty when there is no match. Do not add a choice.

| Sandcastles format | Choose |
|---|---|
| `tutorial` | tutorial |
| `listicle` | listicle |
| `breakdown_explainer` | breakdown-explainer |
| `a_vs_b_comparison` | comparison |
| `ranking_rating_tier_list` | ranking-tier-list |
| `problem_solution` | problem-solution |
| `case_study` | case-study |
| `reaction` | reaction |
| `personal_update` | personal-update |
| `challenge` | challenge |
| `skit_humor` | skit-humor |
| anything else | leave empty, and name the Sandcastles format in the research file |

**hot take** has no Sandcastles match. Leave it for the person or the Ideator to set by hand.

## Where the hook fields come from

Only an analyzed video has a topic, a hook and a format. Analysis costs one credit per video and needs a yes (see "What costs credits" in the skill).

After a yes: call `analyze_video` once with the whole batch, wait about a minute, then call `get_video_details` for each video until `analyzed` is true. Read the fields from its `analysis`. Fill only the fields the analysis actually holds. If it has no on-screen text or no description of the opening shot, Text Hook and Visual Hook stay empty.

If a video comes back skipped for lack of credits, say how many were read and how many were not.
