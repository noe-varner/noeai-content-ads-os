# The two Notion lists research writes to

The person's Content & Ads OS database holds several lists. Two of them hold research: **My Content** (the person's own videos) and **Competitor Outliers** (other people's). In Notion the My Content list shows on a tab called "My Content Data".

Two skills write to them:

- `noeai-shortform-research` (the Researcher) adds the rows and keeps the numbers fresh, from Sandcastles.
- `noeai-analyze-content` fills the breakdown fields on those rows.

Their ids are in `reference/config.md` under "Notion". Never hardcode an id, and never write to a list you found by guessing.

Use whatever Notion connection the person's AI app has. Before the first write of a session, read the list's fields from Notion and check the names below still match. If a field is missing or renamed, stop and tell the person which one. Do not add fields, rename fields or add new choices to a dropdown. If a field's type in Notion differs from the table, Notion is right.

## Write rules

1. **The video's id is the key.** The id is the part of the link that names the video (the code after `/reel/` on Instagram, the number on TikTok, the 11 characters after `v=`, `/shorts/` or `youtu.be/` on YouTube). Search for a row whose URL contains that id before every write; never cut a link at the "?". Notion does not merge rows for you, so skipping the lookup makes duplicates.
2. **New video: add a row.** Fill what you have and leave the rest empty.
3. **Video already there: refresh numbers only.** Views, Outlier Score, Likes and Comments. Leave every text field as it is.
4. **Never write an empty value over a filled one.** The person may have typed it in.
5. **Never overwrite a finished breakdown.** A row with a date in Analyzed is finished. Its breakdown fields change only when the person asks for that video to be redone.
6. **Empty means empty.** No zero, no "n/a", no guess.
7. **Read one row back** after the first write of a session to prove it landed.
8. A text field holds about 2,000 characters in one piece. A long script goes in as several pieces of up to 2,000 characters each, in the same field.
9. **The full words said go in the field named Script on My Content and Transcript on Competitor Outliers.** Use whichever of Script or Transcript the list has. If it has neither, do not drop the words: put them in the row's page body under a heading "Script" and say so in Analysis Note. After writing, read the row back; if the script field is empty while a transcript existed, write it again once, and if it is still empty say so in the report and in Analysis Note.

## My Content (the person's own videos)

| Field | Type | What goes in | Who fills it |
|---|---|---|---|
| Title | title | The first line of the video's `title` from Sandcastles, cut to about 80 characters. On Instagram that `title` is the whole caption, so take the first line only | Researcher |
| URL | link | `platform_url`: the link to the video | Researcher |
| Platform | choice | Instagram, TikTok or YouTube (see below) | Researcher |
| Date Posted | date | `published_at`, the date only | Researcher |
| Views | number | `view_count` | Researcher |
| Outlier Score | number | `outlier_score`, one decimal. Once the own-content routine is on, it works this out itself: the video's views against the person's typical video over their last 30 on that platform | Researcher, then the own-content routine |
| Likes | number | `like_count` from `get_video_details` | Researcher |
| Comments | number | `comment_count` from `get_video_details` | Researcher |
| Shares, Saves, Reach | number | Not in Sandcastles. From Zernio if connected, or typed by the person | analyze-content or the person |
| Skip Rate % | number | The share of viewers who swiped away in the first seconds. From Zernio if it returns it, or from the app's insights screen | analyze-content or the person |
| Hook Rate % | number | 100 minus Skip Rate %. Empty when Skip Rate % is empty | analyze-content |
| Avg Watch Time (s) | number | Seconds, one decimal. From Zernio if connected | analyze-content or the person |
| Engagement Rate % | number | From Zernio if connected | analyze-content or the person |
| Follows | number | Only from the person. Instagram gives follows, profile visits and bio link taps to no connected app, Zernio included. Never a zero | the person |
| Trial Reel | checkbox | Do not touch. The Trial Reels agent ticks it | Trial Reels |
| The breakdown fields | | See "The breakdown fields" below | analyze-content |

## Competitor Outliers

| Field | Type | What goes in | Who fills it |
|---|---|---|---|
| Title | title | The first line of the video's `title` from Sandcastles, cut to about 80 characters | Researcher |
| URL | link | `platform_url` | Researcher |
| Creator | text | The account's handle with an @ | Researcher |
| Platform | choice | Instagram, TikTok or YouTube | Researcher |
| Date Posted | date | `published_at`, the date only | Researcher |
| Views | number | `view_count` | Researcher |
| Likes | number | `like_count`, when Sandcastles returns it | Researcher |
| Comments | number | `comment_count`, when Sandcastles returns it | Researcher |
| Outlier Score | number | `outlier_score`, one decimal | Researcher |
| Why It Worked | text | One or two sentences, only from what the breakdown and the numbers show. Starts with "income claim: do not copy the promise" when the hook promises the viewer money. Empty when there is no breakdown | analyze-content |
| Used | checkbox | Do not touch. The Ideator ticks it when an idea is built from the video | Ideator |
| The breakdown fields | | See below | analyze-content |

Engagement has no field in Competitor Outliers. It goes in the weekly research file.

## The breakdown fields (on both lists)

Text Hook, Spoken Hook, Hook Framework, Hook Type, Visual Hook, Format, Topic, Seed, CTA Type, CTA Keyword, Caption, Duration (s), Analysis Note, Analyzed, and the full script. The script field is the one field whose name differs: **Script** on My Content, **Transcript** on Competitor Outliers (write rule 9).

What goes in each, and the choices for Hook Type, Format and CTA Type, are in the `noeai-analyze-content` skill, `references/fields.md`. That file is the one place they are defined; do not keep a second copy here.

The Researcher writes to these fields in one case only: when Sandcastles already shows a `spoken_hook` or `topic` for a video (it has read some videos before, at no cost to the person), the Researcher may put them in Spoken Hook and Topic on a row where those are empty, word for word. It never sets Analyzed. The breakdown later fills the rest.

## Platform

| Sandcastles says | Choose |
|---|---|
| `instagram` | Instagram |
| `tiktok` | TikTok |
| `youtube-shorts` | YouTube |

LinkedIn is a choice in the list but Sandcastles does not cover it. The person adds those rows by hand.
