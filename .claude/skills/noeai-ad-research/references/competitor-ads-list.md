# The Competitor Ads list, and the research file

## The list

**Competitor Ads** is a list inside the person's one Notion database, "Content & Ads OS". Each row is one ad from another advertiser. Its id is in `reference/config.md` under "Notion". Never hardcode an id, and never write to a list you found by guessing its name.

Use whatever Notion connection the person's AI app has. Before the first write of a session, read the list's fields from Notion and check the names below still match. If a field is missing or renamed, stop and tell the person which one. Do not add fields, rename fields, or add a new choice to a dropdown. If a field's type in Notion differs from the table, Notion is right.

| Field | Type | What goes in |
|---|---|---|
| Title | title | The advertiser, a colon, then the first words of the headline (or of the primary text when there is no headline), about 80 characters in all |
| Advertiser | text | The name the ad runs under |
| Ad Library URL | link | `https://www.facebook.com/ads/library/?id=<the ad's number>`. This is the key: one row per link |
| Format | choice | Image, Video or Carousel |
| Headline | text | The bold line beside the button, word for word |
| Primary Text | text | The main words above the picture, word for word, line breaks kept |
| CTA | text | The words on the button |
| Landing Page URL | link | Where the button goes |
| Started Running | date | The day the ad started |
| Days Running | number | Whole days from Started Running to today, for an ad still running. For an ad that has stopped, leave the number it had |
| Still Active | checkbox | Ticked while the ad is still in the library as active |
| Angle | text | One angle name from the table in `SKILL.md` |
| Why It Works | text | One or two sentences, only from what you can see in the ad and its dates |
| Creative File URL | link | The link to the picture or video file |
| Platforms | multi-choice | Facebook, Instagram, Messenger, Audience Network |
| Used | checkbox | Do not touch. The Ad Creator ticks it when an ad is modelled on the row |

Anything with no field goes in the row's page, under a plain heading: the words written on the picture, the spoken hook of a video, the other pictures of a carousel, how many copies of the ad are running.

## Write rules

1. **The Ad Library URL is the key.** Look it up in the list before every write. Notion does not merge rows for you, so skipping the lookup makes duplicates. Write the link in the one form above, so the same ad always matches.
2. **New ad: add a row.** Fill what you have and leave the rest empty.
3. **Ad already there: refresh three fields only.** Days Running, Still Active and Creative File URL (the old link may have expired). Leave every text field as it is; the person may have edited it.
4. **Never write an empty value over a filled one.**
5. **Empty means empty.** No zero, no "n/a", no guess. An ad with no start date has no Days Running.
6. **Only untick Still Active when you are sure.** An ad missing from a new search has stopped only if that search returned every active ad the advertiser has, meaning fewer ads came back than the most you asked for. If the search hit its limit, the ad may simply not have been in the first 100. Leave it ticked.
7. **Read one row back** after the first write of a session to prove it landed.
8. A text field holds about 2,000 characters in one piece. Longer text goes in as several pieces in the same field.
9. Rows whose title starts with "EXAMPLE:" are samples that came with the template. Never edit them and never count them as the person's research.

## Why It Works: what may go in it

Only what the ad itself shows. Good: "Running 140 days. Opens with a customer's own words, then one clear next step." Not allowed: a guess at its results ("probably their best seller"), or a number you did not read.

Start the field with **"income claim: do not copy the promise"** when the ad promises the viewer money or a guaranteed result. Start it with **"personal claim: do not copy the wording"** when it tells the viewer something about themselves ("struggling with your weight?"). Both get ads rejected, and the person's own ads never do either.

## The research file

One file per search session, in `ads/1-research/`, named `ad-research-YYYY-MM-DD.md`. A second search the same day goes in the same file under its own heading.

```markdown
# Ad research: YYYY-MM-DD

Searched: <advertisers and keywords>
Route: <Apify / Meta Ads connector / pasted by you>
Country: <code>   Ads read: <n>   Saved to Notion: <n new>, <n refreshed>   Cost: <what the route reported, or "nothing">

## What is working

**Angles.** <which angles the long-running ads use, most common first, with a count>
**Hooks.** <the opening lines that repeat, quoted, each with its ad's link>
**Formats.** <picture, video or carousel, and what kind: a customer's words, a screenshot, a person talking to camera>
**Offers.** <what they ask the viewer to do and what they give: a free call, a free guide, a trial, a price>

## The ads

| # | Advertiser | Days running | Format | Opening line | Angle | Link |
|---|---|---|---|---|---|---|
| 1 | ... | ... | ... | "..." | ... | <Ad Library URL> |

## Too new to tell
<ads running under two weeks, listed with links, no ranking>

## Not covered
<advertisers with no page id, ads with no start date, ads built from parts, anything a route could not give>

## Do not copy
<ads flagged for an income claim or a personal claim, with the line that is the problem>
```

Every line in "What is working" has to point at ads in the table. If only three ads were long-running, say that the read is thin, and do not stretch it into a pattern.

## The picture on each row

The **Competitor Ads** tab is a gallery: it shows each ad's picture, like the Meta Ad Library does. The picture it shows is the row's page cover. So for every row you add, set the page cover to the ad's picture (for a video ad, its thumbnail).

Meta's own picture links stop working after a few days, so a cover set from Meta's link goes blank later. If your Notion tool can upload a file, upload the picture and use that as the cover. If it can only take a link, use the link and tell the person once: "The thumbnails come from Meta and fade after a few days. Tell me which ads you want to keep and I will save their pictures." The **Competitor Ads Data** tab is the same rows as a table.

