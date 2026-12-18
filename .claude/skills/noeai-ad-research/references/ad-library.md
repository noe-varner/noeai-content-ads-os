# Searching the Meta Ad Library

The Meta Ad Library is a public website where Meta shows every ad now running on Facebook, Instagram, Messenger and its partner apps: https://www.facebook.com/ads/library. Anyone can look. This file is how the Ad Researcher reads it.

There are three ways in. Use the first one that is available and say which one you used.

| Route | Needs | Gives | Cost |
|---|---|---|---|
| 1. Apify (main) | Apify connected (`apps/apify.md`) | Everything: the words, the start date, the picture or video link, the landing page | A small charge per ad, from the person's own Apify balance |
| 2. Meta Ads connector (backup) | The Meta Ads connector, on an account with at least one active ad (`apps/meta-ads.md`) | The words, the advertiser, a date and a link to view the ad. It may not give the picture or video link | Nothing |
| 3. By hand | Nothing | Whatever the person pastes | Nothing |

## The search link

Routes 1 and 3 both start from an ordinary Ad Library link. Build it like this.

**One advertiser** (exact; only that advertiser's ads):

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=COUNTRY&is_targeted_country=false&media_type=MEDIA&search_type=page&sort_data[direction]=desc&sort_data[mode]=total_impressions&view_all_page_id=PAGE_ID
```

**A keyword** (broad; everyone whose ad uses those words):

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=COUNTRY&is_targeted_country=false&media_type=MEDIA&search_type=keyword_unordered&sort_data[direction]=desc&sort_data[mode]=total_impressions&q=KEYWORD
```

- `COUNTRY`: the two-letter code of the country the person sells in (US, GB, AU). Ask once and save it; use `ALL` only if they ask for every country.
- `MEDIA`: `all`, `image_and_meme` (pictures only) or `video`.
- `PAGE_ID`: the advertiser's number in the Ad Library, from `reference/config.md`. It is not their handle.
- `KEYWORD`: the words, with spaces written as `%20`.

### Finding an advertiser's page id

The page id is the long number after `view_all_page_id=` when you are looking at one advertiser in the Ad Library.

- **The person can find it in a minute.** They open https://www.facebook.com/ads/library, pick their country and "All ads", type the advertiser's name, and click the advertiser in the dropdown. They copy the address from the browser and paste it to you. The number is in it.
- **Or you find it.** Run one keyword search on the advertiser's name. Every ad in the result carries its advertiser's name and page id. Show the person the names that match, with one ad each, and ask which is theirs. Brands with similar names are common; never pick for them.

Save the id in `reference/config.md` so this is done once per advertiser.

## Route 1: Apify

Apify is the pay-as-you-go service the Researcher already uses. It has a program (Apify calls them "actors") that reads Ad Library pages: `curious_coder/facebook-ads-library-scraper`.

**Before the first search**, look the actor up (`fetch-actor-details`). Looking it up is free. Read its current price and its input fields from what comes back, and tell the person the price in plain words. When this was written it charged a fraction of a cent per ad, so a search of 100 ads cost under ten cents; the live price is the one that counts.

**Input**, one search at a time:

```json
{"urls": [{"url": "<the search link>"}], "count": 100, "scrapeAdDetails": false}
```

**Always send `count`.** It is the most ads the run may read, and the actor charges per ad. Without it the actor reads every ad that matches, and a broad keyword can match thousands. 100 is enough to see what an advertiser is doing. Go above 100 only when the person asks for it by number. If the actor's input fields have changed since this was written, use the field its own page names for "maximum ads" and say so.

Run it, wait for it to finish, then read the results. Run advertisers one after another, not together. *Why: several at once get refused, and one at a time lets you report the cost of each.*

**What comes back, and where it goes.** Each ad is one item. The names below are the ones the actor used when this was written; if one is missing, look for the same thing under a similar name before leaving the field empty.

| From the actor | Goes to this field in Competitor Ads |
|---|---|
| `ad_archive_id` | Ad Library URL, written as `https://www.facebook.com/ads/library/?id=<that number>` |
| `snapshot.page_name` | Advertiser |
| `snapshot.display_format` | Format: `IMAGE` is Image, `VIDEO` is Video, `CAROUSEL` is Carousel. See "Ads built from parts" below for anything else |
| `snapshot.title` | Headline |
| `snapshot.body.text` | Primary Text, exactly as written, line breaks kept |
| `snapshot.cta_text` | CTA (the words on the button, such as "Learn more") |
| `snapshot.link_url` | Landing Page URL |
| `start_date` | Started Running. It arrives as a count of seconds since 1970; turn it into a date |
| `is_active`, or the fact that the search was for active ads | Still Active |
| `publisher_platform` | Platforms: `facebook` is Facebook, `instagram` is Instagram, `messenger` is Messenger, `audience_network` is Audience Network. Skip any other value |
| Picture: `snapshot.images[0].original_image_url`, or `resized_image_url`. Video: `snapshot.videos[0].video_hd_url`, or `video_sd_url` | Creative File URL |

A video also carries a still picture (`video_preview_image_url`). Use it to look at the opening frame.

**Ads built from parts.** Some ads have no fixed picture or words: Meta assembles them for each viewer from a set the advertiser uploaded. They show a format the list has no choice for, and their words can look like `{{product.name}}`. If such an ad has a picture or video, save it under the format that matches what it has. If it has neither, skip it and count it in your report as "built from parts, nothing to save".

**A carousel** is an ad with several pictures the viewer swipes through. Save the first picture's link in Creative File URL and list the others in the row's page.

## Route 2: the Meta Ads connector

The official Meta Ads connector has an Ad Library search. Use it when Apify is not connected, or when the person would rather not spend anything.

- It only answers for an account that has at least one active ad. A brand-new advertiser gets an error. Say so and move to route 3.
- Search by the advertiser's page id, or by keyword. Ask for active ads, the person's country, and the most it allows in one search (50 when this was written).
- It is made for looking things up, one search at a time, when the person asks. Do not loop it over a long list of advertisers or keywords to copy the library.
- Fill the fields it returns and leave the rest empty. It gives a link to view each ad; if it does not give a start date or a picture link, those fields stay empty and you say so. An empty Started Running means the ad cannot be ranked by how long it has run; list it separately.

## Route 3: by hand

Works with nothing connected.

1. Give the person the search link for their advertiser or keyword, and tell them: "Open this, scroll, and for each ad you want me to keep, click the three dots on it, choose **Copy ad link**, and paste the links here."
2. For each link, ask for what you cannot see: the date after "Started running on", the headline and the main text (they can copy them from the ad), the words on the button, and whether it is a picture, a video or a carousel. A screenshot of the ad dropped into the chat gives you most of this in one go; read it and confirm the date with them.
3. If your app has a browser you can use, you may open each link yourself and read the ad, since the Ad Library is public and needs no sign-in. Read only. Never sign in, and never download from it without the person's yes.
4. Creative File URL stays empty unless they give you a link. Say that the Ad Creator can still work from a screenshot.

Mark these rows "pasted by you" in the research file, so nobody reads them as a full sweep of that advertiser.

## What the Ad Library does not show

Say this once, the first time the person asks which ad is "the best":

- **No results.** It does not show how much was spent, how many people clicked or how many bought. Nobody outside the advertiser sees those.
- **So the order is a guess.** Sorting by how long an ad has run is the best public signal there is. It is still a signal, not proof.
- **The picture links stop working.** Meta's links to a picture or video expire after a while. The row keeps the Ad Library URL, which lasts as long as the ad is in the library.
