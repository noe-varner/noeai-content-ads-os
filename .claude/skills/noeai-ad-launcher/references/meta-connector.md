# Meta's Ads connector: how to build with it

Meta's official Ads connector lets you read and build in the person's ad account. Its address is `https://mcp.facebook.com/ads`. It is the only connection you build or switch on through; the other one, Zernio, is for reading and pausing only (`zernio-route.md`).

**Be sure these are Meta's tools before any call that changes the account.** They sit in your own tool list, as part of a connector your app names as Meta's, and where your app shows its address it is on `mcp.facebook.com`. A tool with a similar job that you found through Zernio's or Composio's search tool, or that belongs to a provider you cannot name, is not this connector: never build, switch on or change a budget with it. If you cannot tell, stop and ask the person to read you the connector's name and address from their app's Connectors settings. They add it in their AI app's connector settings and approve it with their own Facebook login. You never see their password.

**Read the tool's own description before each kind of call.** Meta changes this connector often, and the description is always newer than this file. Where they disagree, the description wins. Lines marked *(schema)* were read from the connector's own tool descriptions when this was written. Lines marked *(run)* were learned building real campaigns. Nothing here was run for this course in a member's account.

Every tool asks for a few housekeeping fields (a conversation id, the model name, what the person asked for). Fill them as the tool describes. Never put the person's name or contact details in them.

## The tools you use

| Need | Tool | Notes |
|---|---|---|
| List ad accounts | `ads_get_ad_accounts` | The first-run check. Also gives the currency and whether the account can be read |
| Page and Instagram account | `ads_get_ad_account_pages`, `ads_get_ig_accounts` | Every ad needs a Page; Instagram placements need the Instagram account |
| Tracking | `ads_get_datasets` | Lists the account's tracking (pixel or dataset) |
| Customer lists | `ads_get_ad_account_custom_audiences` | To find a list of buyers to leave out |
| Read campaigns, ad sets, ads | `ads_get_ad_entities` | Live by default; `object_state=draft` reads drafts |
| Upload an image or video | `ads_creative_upload_media` | See "Media" |
| Create | `ads_create_campaign`, `ads_create_ad_set`, `ads_create_ad` | In that order |
| Edit, or pause | `ads_update_entity` | Never used to switch on |
| Preview an ad | `ads_get_ad_preview` | The check before publishing |
| Publish drafts, or switch on | `ads_activate_entity` | Only after the person's yes |

If a tool named here is missing, look through the connector's tool list for the nearest one and read its description. If nothing does the job, say so and give the person the clicks.

## Draft mode

On most accounts the connector works in draft mode *(schema)*:

- Everything you create lands as a **draft**. A draft cannot spend.
- An edit to something already live is **staged**, not applied. It goes live at the next publish. Tell the person it is pending.
- **A pause on its own is the exception.** Updating a live campaign, ad set or ad with only `{"status":"PAUSED"}` takes effect at once. Do not call the publish tool afterwards; that can undo the pause or publish other edits. Confirm with a read.
- Drafts are per person: you see what this login staged, not what a agent staged.

Draft mode is still being rolled out *(schema)*. If a draft read fails, the account is not in draft mode: then a create makes a real object straight away, so **create everything with status paused** and switch on later, one at a time, campaign first.

**The trap** *(run)*: a new draft ad is staged as "on". If you publish the campaign as it is, the ads go live and spend immediately. Set every new campaign, ad set and ad to paused **before** publishing.

## Money

*(schema)* When you **write** a budget, it is a whole number in the currency's smallest unit: the amount times the account's `currency_offset` from `ads_get_ad_accounts`. For dollars, pounds and euros that is times 100, so 20.00 a day is `2000`. For currencies with no cents, such as yen, it is times 1.

When you **read** a live budget or spend back, it comes in normal units (20.00 is 20). Amounts inside a **draft** read are in the smallest unit again.

Getting this wrong is a budget 100 times too big or too small. Always read the budget back and say it to the person in their own currency.

## Ad set

Beyond the obvious fields:

| Field | What to do | Why |
|---|---|---|
| Start time | Always set one | *(run)* Publishing fails with "start time required" without it |
| Countries | A real list, every time | See "Countries" below |
| Age | Minimum between 18 and 25, no hard maximum, when Advantage+ audience is on | *(schema)* A hard upper age is rejected with it on. A narrower range goes in as a suggestion; the tool description shows how |
| Advantage+ audience | On | *(schema)* Meta's recommended setting. Only turn it off if the person asks, or the ad set must reach a customer list and nobody else |
| Excluded audiences | The buyers list, if there is one | So you do not pay to reach people who already bought |
| Advertiser and payer | The person's legal or business name, if the ad set reaches the EU | Meta requires it there. Ask the person; never guess a name |

Some countries need a verified advertiser *(schema)*. If Meta refuses with an "advertiser is missing" error, the reply lists the choices and the next step. Show the person; they pick.

If an ad set comes back tagged as a regulated category (finance, housing, jobs) and the person's offer is none of those, tell them. Do not clear it or keep it without asking.

### Countries

*(run)* Each of these cost a failed build or wasted money:

1. **"Worldwide, minus a list of countries" does not save.** Exclusions only hold when at least one real country is included. The connector returns "Invalid Countries"; Ads Manager can accept the list and silently drop it.
2. **Never retry with the countries left out.** That call succeeds, and leaves the ad set worldwide.
3. Some country codes are refused in any list (countries under sanctions). Remove them and say so.
4. After any change to the audience on a live ad set, read it back. A change can leave the ad set paused.
5. The read-back must show a country list. If it does not, the ad set is not safe to switch on.

## Media

The image or video has to be in the ad account before an ad can use it.

- *(run)* What has worked: `ads_creative_upload_media` with the local-file option. It opens Meta's own upload window in the chat and the person picks the files. Have them put the files in one folder first, images and videos apart.
- *(run)* An upload-by-link tool may answer that it is "gradually being rolled out". That is not a connection problem; use the local-file way.
- *(run)* Images the person uploads through Ads Manager's own media library may not show up to the connector. Videos usually do. If an image cannot be found, upload it through the connector.
- If no upload path works, stop and use the build sheet (`build-sheet.md`) for the ads.

A video ad needs a cover image *(run)*. The automatic one is tiny and blurry. The Ad Creator saves the cover beside the video, under the video's name, without its ending, plus `-cover.jpg`: `ads/2-creative/<batch>/final/<ad-name>.mp4` (or `.mov`) and `ads/2-creative/<batch>/final/<ad-name>-cover.jpg`. Before uploading, compare both files with the fingerprints written at approval (Step 1 of `SKILL.md`) and stop if either differs. Upload both, the cover as an image, and pass the cover as an image hash only. Passing it as a link as well gets the ad rejected at publish. If there is no `-cover.jpg` beside the video, hand the ad back to the Ad Creator for one; do not build the ad without it.

## Building the ad

*(run)* Build the creative **inside the ad** (inline), not with a separate create-creative call. The separate call has added old call-to-action fields that stop the ad showing in many placements. If a preview warns that the ad "won't deliver to N placements", that is the cause: rebuild the creative inline with the button's value holding only the link.

*(run)* Put the Instagram account id at the top level of the creative, next to the Page id. Nested deeper, or missing, publish fails with "no Instagram account selected".

**One image:** the image, the primary text, the headline, an optional description, the link and the button.

**One video:** the video, its cover, the primary text, the headline, the link and the button.

**A different shape per placement** (for example a 4:5 image in the feed and a 9:16 one in Stories and Reels): the tool description for `ads_create_ad` shows the current way. Two things to know *(run)*: these ads can look empty in Ads Manager's draft screen while being fine, so trust the preview; and the Instagram Explore placement has been renamed before, so use the names the tool lists.

**The button** is one of Meta's fixed choices (Learn More, Sign Up, Book Now, Shop Now and others). Pick the closest to what the landing page asks for and show it in the plan.

**The link goes straight to the landing page.** No link shortener and no redirect in between. *Why (run): extra hops can break tracking, and then results stop being counted.*

**Meta's automatic changes to your ad** (Meta calls them Advantage+ creative enhancements) can rewrite text, crop or brighten the image, or add music. Ask the person once whether they want them. If they want the ad shown exactly as made, turn them off the way `ads_update_entity` describes, then check the published ad: Meta has still added its own suggested headlines on occasion.

## Publishing

`ads_activate_entity` does two different jobs *(schema)*:

- **Publish drafts:** pass every staged id to publish, including new parents, and leave "publish as active" off. Each thing keeps the on or off status you staged.
- **Switch on something live:** one at a time, campaign first, then ad sets, then ads. A parent does not switch on its children.

The reply to a publish is "PUBLISHING". That is a handoff, not proof. Read the live account. Never retry only because it is slow.

After publishing, a status of "in process" or "in review" is normal while Meta checks the ad.

If publish is refused for a validation error, the reply names the object and the problem. Fix that one thing and publish again. Do not use the "ignore errors" option without showing the person the errors first.

## Reading back

Use `ads_get_ad_entities` on the live account and ask for the fields you need: status and effective status, the daily budget, the audience (`targeting`) on ad sets. Check against the plan line by line.

One thing a read can get wrong *(run)*: whether Advantage+ audience is on. Meta has switched it on for ad sets while the read still said off. If it matters, ask the person to look at the ad set in Ads Manager and tell you what it says.

## Copying a winner

Create the new ad with a reference to the original creative's id and nothing else about the creative. The copy keeps the original post's likes and comments. Never rebuild a winner to tidy a field.

## Errors seen before

| What you see | Cause | Fix |
|---|---|---|
| Preview: "won't deliver to N placements" | Old call-to-action fields on the creative | Inline creative; the button's value is the link only |
| Publish: maximum age | A hard upper age with Advantage+ audience on | Remove the hard maximum |
| Publish: start time required | No start time on the ad set | Set one |
| Publish: no Instagram account selected | Instagram account id missing or nested | Top level of the creative |
| Publish: redundant cover (video) | Cover passed as a link | Cover as an image hash only |
| "Invalid Countries" | Worldwide with exclusions, or a refused country code | Include real countries. Never retry with countries left out |
| Draft ad shows no media in Ads Manager | Per-placement ads look empty as drafts | Check the preview |
| A second campaign appeared | A create was retried after an error | Read first, always. Tell the person; with a yes, pause the duplicate |
| The build stopped halfway | Replies too long for one session | Small groups, with a written list of what is done |

## What the connector cannot do

- Some audience choices based on behaviour (for example "people who run a Facebook Page") cannot be looked up. Give the person the clicks in Ads Manager, then read the ad set back to confirm it took.
- Automatic rules ("pause if cost goes over X"). The person sets these in Ads Manager if they want them.
- Anything about billing or payment methods. Always the person.
