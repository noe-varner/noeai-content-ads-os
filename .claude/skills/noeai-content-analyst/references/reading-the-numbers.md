# Reading the numbers

Every sum the Content Analyst does, with the reason for it. The example at the end uses made-up videos.

## The fields you use

All from the person's My Content list. Field names are exact.

| Field | What it is | Used for |
|---|---|---|
| Title, URL | the video's name and link | naming a video in the read |
| Platform | Instagram, TikTok or YouTube | keeping each platform apart |
| Date Posted | the day it went up | the 90-day window, and leaving out videos under 3 days old |
| Views | plays | the stand-in when Outlier Score is empty |
| Outlier Score | views against their own normal over their last 30 videos on that platform; 1.0 is normal, 3.0 or more is a strong video | the main measure |
| Skip Rate % | share of viewers who swiped away in the first seconds (Instagram) | does the hook hold people |
| Hook Rate % | 100 minus Skip Rate %. The same fact the other way round | say one of the two, never both |
| Avg Watch Time (s) | seconds the average viewer stayed | does the video keep people |
| Duration (s) | the video's length in seconds | to read watch time fairly |
| Saves, Shares | kept for later, sent to someone | read per 1,000 views |
| Likes, Comments, Reach, Engagement Rate % | shown if the person asks | never the basis of a call |
| Hook Type, Format, Topic | the breakdown | the three ways you group |
| Spoken Hook, Text Hook, Visual Hook, Hook Framework | the opening, word for word | quoted under a working hook type |
| Seed, CTA Type, CTA Keyword | the video's point and its ask | CTA Type can be a fourth grouping if they ask |
| Analyzed | the date the breakdown was made | empty means no breakdown |
| Trial Reel | ticked on trial reels | left out |
| Script (named Transcript on some lists) | everything said in the video, word for word | read it when the person asks about one video; a breakdown whose script is really missing (the check is below) goes under "What I could not see" |
| Follows | typed in by the person | shown if filled; never guessed |

An empty number is "not known", never zero. Leave that video out of that one sum and carry on.

**Is the script really missing?** The breakdown saves the script in one of three places, so look in all three before you call it missing. Use the same check in a read and before a "fill in my missing scripts" repair:

1. The field named **Script**. If the list has no Script field, the field named **Transcript**. If it has both, Script.
2. The row's page body, under a heading "Script". *Why: a long script, or a list with neither field, is saved there.*
3. The Analysis Note. If it starts with "No script", the video has no words or could not be read, and nothing is missing.

A script is missing only when the row has an Analyzed date, places 1 and 2 are both empty, and the note does not start with "No script". Only those rows are counted, and only those are offered for the paid repair. *Why check all three: a repair costs about 8 cents a row, and a row whose script is in the page body needs none.*

**Three numbers no app can give you: follows, profile visits and bio link taps.** Instagram shows them only inside its own app, on each video's insights screen. Zernio does not have them. Never write one, never treat an empty one as zero, and say so under "What I could not see" on every read.

## 0. What the outlier score is

The own-content routine works it out and writes it on each row (step 3b of `routines/own-content.md`). You read it; you do not recalculate it.

- It takes the person's last 30 videos on the same platform posted before this one (fewer if there are not 30 yet; it needs at least 5).
- It finds their **typical video**: the middle one when those are put in order by views.
- Outlier score = this video's views ÷ the typical video's views.

How to say it: "Your outlier score is a video's views against your normal over your last 30 videos. 1.0 is a normal video for you. 3 or more is a strong video."

*Why 30: far enough back to be steady, recent enough to be about now.*

*Why the typical (middle) video and not the plain average: say 29 videos got about 1,000 views and one got 300,000. The plain average is about 11,000, so a video with 4,000 views, four times what usually happens, would score 0.4 and look like a flop. Against the middle video it scores 4.0, which is the truth.*

**3.0 or more = a strong video.** List every counted video at 3.0 or more in the read. It is a fact about that one video. It is not a call on its hook type, format or topic; those still need 3 videos.

## 1. Their middle video

For one platform, put the outlier scores of all counted videos in order and take the middle one. With an even count, take the two in the middle and halve their sum.

*Why: this is "a normal recent video" for this person. Every group is measured against it, so "working" always means "better than the rest of what you posted lately", not better than some outside number.*

**If Outlier Score is empty on any counted video on that platform** (it stays empty until the person has 5 earlier videos there), do not mix: for every video on that platform, use its Views divided by the middle Views of the counted videos on that platform. Say in "What I could not see" that you did this. If that middle Views is 0, do not divide: show each video's views as they are, make no call for that platform, and say why.

**If their middle is under 1.0**, their recent videos are running below their longer-term normal. Say it once, plainly, and carry on. It does not change any call.

## 2. A group's middle

For each Hook Type, each Format and each topic group: count the videos and take the middle outlier score the same way.

Then divide the group's middle by their middle video. That one number gives the call. If their middle video is 0, do not divide: show each group's middle as it is, make no call, and say so under "What I could not see". *Why: dividing by zero gives no number, and a made-up one would be a guess.*

| Group's middle ÷ their middle video | Videos in the group | Call |
|---|---|---|
| any | 1 or 2 | Too early |
| 1.25 or more | 3 or more | Working |
| 0.75 or less | 3 or more | Not working |
| between | 3 or more | About your normal |

*Why a quarter either side: videos vary a lot from one to the next. A group has to stand clearly apart before it is worth changing what the person films.*

*Why the middle of the group and not its best video: a group with one big video and two weak ones is not a working group. The middle shows what usually happens.*

Say it as a plain comparison: "1.4 times your middle video", "about two thirds of your middle video".

## 3. Topic groups

Topic is typed freely, so two videos on the same subject can carry different words ("client onboarding emails" and "onboarding new clients").

- Put videos together when a viewer would call them the same subject.
- Name each group in two or three plain words.
- In the read, list the videos in each group that has 3 or more, so the person can move one.
- A video belongs to one topic group. If it fits two, pick the one its hook is about.
- Do not stretch a group to reach 3. Two videos about one subject and one about something near it is a group of two: too early.

## 4. Instagram: the first seconds and beyond

Only for a group with 3 or more videos that have the number. Always next to the same number for all their counted Instagram videos.

- **Skip rate:** the group's middle against their overall middle. 5 points or more lower: "this opening holds more people than your normal". 5 points or more higher: "more people leave at the start". Inside 5 points: "about the same". *Why 5 points: smaller gaps come and go between any two videos.*
- **Watch time:** the middle seconds. A longer video naturally collects more seconds, so when Duration (s) is filled, also give watch time as a share of the length (watch time ÷ duration), and compare that. When Duration is empty, give the seconds and say the videos' lengths are not known.
- **Saves and shares per 1,000 views:** saves ÷ views × 1,000, per video, then the middle. Same for shares. A quarter or more above their overall middle: "kept or passed on more than your normal".

These explain the call. Two common readings:

- **Views up, skip rate about the same:** the group is being shown to more people, and the opening is not the reason. Look at saves and shares.
- **Views normal, skip rate clearly lower:** the opening is doing its job. Worth saying, because the Scripter can reuse it.

When the two point in different directions, say both. Do not pick the one that makes a tidier story.

## 5. Small numbers

- A share or a rate worked out on a video with very few views swings wildly. If a video has under 500 views, leave it out of the per-1,000 sums and say so.
- With exactly 3 videos in a group, always add "so far".
- Never rank groups that are too early against each other.

## A worked example (made-up videos)

A person has 10 counted Instagram videos. Their outlier scores, in order:

`0.5, 0.6, 0.7, 0.8, 0.9, 1.1, 1.2, 1.6, 1.9, 2.4`

**Their middle video:** the two in the middle are 0.9 and 1.1, so 1.0.

**By format:**

| Format | Videos | Their scores | Middle | ÷ 1.0 | Call |
|---|---|---|---|---|---|
| listicle | 4 | 1.2, 1.6, 1.9, 2.4 | 1.75 | 1.75 | Working |
| tutorial | 3 | 0.5, 0.6, 0.9 | 0.6 | 0.6 | Not working |
| personal-update | 2 | 0.7, 1.1 | 0.9 | 0.9 | Too early (2 videos) |
| comparison | 1 | 0.8 | 0.8 | 0.8 | Too early (1 video) |

**Skip rate:** their overall middle is 58. The four list videos have 49, 51, 53 and 60, middle 52. That is 6 points lower: the list openings held more people than their normal.

**What the person hears:**

> "On Instagram I counted 10 videos. Your four list videos sit at 1.75 times your middle video so far, and fewer people swiped away at the start: 52 in 100 against your usual 58. Your three tutorials sit at about 0.6 times your middle video. I would make another list video this week and pause tutorials for now. Your two personal updates and your one comparison are too early to call."

Note what is not said: nothing about what the next list video will get, and no number from anyone else's account.
