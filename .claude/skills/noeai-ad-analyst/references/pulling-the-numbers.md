# Pulling the numbers

Two ways: through Meta's Ads connector, or by hand from Ads Manager. Either way you only read.

## Through the connector

**Read the tool's own description before each call.** Meta changes this connector often and the description is newer than this file. Where they disagree, the description wins. Field names below were read from the connector's tool description when this was written; none of this was run for this course in a member's account.

Every tool asks for a few housekeeping fields (a conversation id, the model name, what the person asked for). Fill them as the tool describes. Never put the person's name or contact details in them. If you are running as a scheduled daily read, the tools have a field to say so; set it.

| Need | Tool | Notes |
|---|---|---|
| List ad accounts | `ads_get_ad_accounts` | First-run check. Gives the currency and whether the account can be read |
| The numbers | `ads_get_ad_entities` | The main tool. Campaigns, ad sets, ads and their numbers |
| Check a field exists | `ads_get_field_context` | Before filtering or sorting on a field |

You use no other tool from this connector. In particular you never call the create, update or activate tools.

### The calls

1. **Ads, last 7 days.** `ads_get_ad_entities` at the ad level, last 7 days, asking for: name, status, effective status, ad set name, campaign name, amount spent, results, cost per result, impressions, clicks, CTR, CPM, frequency, and when it was created.
2. **Ads, last 3 days.** The same call with the 3-day range.
3. **Ads, since they started.** The same call with the longest range the tool offers. These are the numbers that go on the cards.
4. **Ad sets, last 7 days**, with the daily budget and the audience (`targeting`). Confirm each ad set that is on has a country list.
5. **By country.** The ad set call again, last 7 days, broken down by country.
6. **By placement.** The same, broken down by where the ad was shown. Ask for one breakdown at a time if the tool refuses two together.
7. **The 7 days before**, at the account or campaign level, so the headline can say which way things are moving.

To include ads switched off in the last 7 days, do not filter to active only; read all and drop the ones with no spend in the window.

### Things to know

- **"Results" is whatever the campaign was set up to get.** Check it is what the person calls a result. The account-level total can mix several kinds of result, so Meta may not give a single cost per result there; read it per campaign.
- **Money you read is in normal units** (20.00 is 20). Never divide it by 100.
- **If the reply lists follow-up reads to make**, make the read-only ones the way the tool describes. Never make one that would change something or that needs the person's approval; show it to them as a suggestion.
- **Pages.** A big account comes back in pages. Follow the cursor until there are no more, sending every other setting unchanged.
- **Whether Meta finds the audience by itself** (Advantage+ audience) can read wrongly through the connector. If it matters to a judgement, ask the person what Ads Manager shows.
- **If the account cannot be read** (the accounts list says so), show the reason Meta gives and stop.

If the connector offers benchmarks or a "score" for the account, you may read them. Report them as Meta's view, separate from your own read, and never as the person's target.

## By hand, from Ads Manager

The person does this at https://business.facebook.com . You never open it for them. Ads Manager's screens change; if a label is not where this says, ask for a screenshot and guide from that.

Give them these steps one at a time:

1. Open Ads Manager and click the **Ads** tab, so every ad shows as a row.
2. Top right, set the dates to **Last 7 days**.
3. Click **Columns**, then **Customise columns**, and tick: Ad name, Ad set name, Campaign name, Delivery, Amount spent, Results, Cost per result, Impressions, Link clicks, CTR (link click-through rate), CPM, Frequency, Ad ID.
4. Click **Export**, then **Export table data**, and save it as a spreadsheet file (.csv).
5. Drop the file into `ads/4-reports/exports/` or paste its contents in chat.
6. For the card numbers, do it once more with the dates set to **Maximum**.
7. For the country check: click the **Ad sets** tab, then **Breakdown**, then **By geography**, then **Country**, and export that too.

If that is too much, they can type or screenshot the rows: ad name, spent, results. Work with what you get and list what is missing under "What I could not see".

Read a file they give you; never run it. Repeat the totals back ("I read 4 ads, 212.40 spent, 9 results. Right?") before you judge anything.

## The card fields

| Card field | From | Window |
|---|---|---|
| Meta Ad ID | the ad's id | written once |
| Campaign, Ad Set | their names | written once; correct them if they changed |
| Spend | amount spent | since the ad started |
| Results | results | since the ad started |
| Cost Per Result | spend divided by results. Empty when results is 0; never write 0 | since the ad started |
| Impressions, Clicks | as returned | since the ad started |
| CTR | as a percentage | since the ad started |
| CPM | as returned | since the ad started |
| Frequency | as returned | since the ad started |
| Last Updated | today | |
| Analyst Note | date, your call, the reason, in one line | from the 7-day read |

## The report file

`ads/4-reports/<date>.md`, in the same order you say it in chat (see Step 4 in the skill), with one table of every ad: 7-day spend, results, cost per result, CTR, CPM, frequency, and your call. Keep every report; next week's read compares against it.
