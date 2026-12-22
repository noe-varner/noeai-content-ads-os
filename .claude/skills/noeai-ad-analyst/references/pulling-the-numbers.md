# Pulling the numbers

Three ways: through Meta's Ads connector, through Zernio, or by hand from Ads Manager. Whichever way, you only read. Which of the first two to use is the person's ads route, found by the rule in `apps/meta-ads.md` under "How the agent checks it".

## Through Meta's connector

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

## Through Zernio

Zernio is the second way into the person's ad account. It keeps its own saved copy of the ad numbers, refreshed about once an hour, and it can also ask Meta a live question. Nothing here was run for this course in a member's account; tool names were read from Zernio's own tool descriptions when this was written. **Read each tool's own description before you call it.**

**Finding the tools.** Zernio's ads tools are not in the main tool list. Find them by what they do with Zernio's search tool (`search_tools`), and run them with its run tool (`call_tool`). Through Composio, use Composio's search tool and run tool the same way. Names can differ between Zernio's current address, its older one, and Composio, so match on what a tool does.

**Two ids, never mixed up,** both under "Ads" in `reference/config.md`: `Ad account id` is Meta's own (a number, often with `act_` in front; with or without, the same account), and `Zernio ads connection id` is Zernio's own id for its link to that account. Send each tool whichever its description asks for. *Why: one Zernio connection can see several ad accounts.* Check that the ads you read back belong to the ad account written down, and leave out any that do not.

| Need | Tool when this was written | Notes |
|---|---|---|
| List ad accounts | `ad_accounts_list_ad_accounts` | First-run check |
| Every ad, with its saved numbers | `ad_campaigns_list_ads` | Name, id, state and the saved numbers. Comes in pages: read every page |
| Campaigns | `ad_campaigns_list_ad_campaigns` | |
| One ad, ad set or campaign with what is under it | `ad_campaigns_get_ad_tree` | To get each ad's ad set and campaign names |
| The whole account's total, day by day | `ad_campaigns_get_ads_timeline` | All ads added together for each day. It is never one ad's numbers. Used only to check the account's total |
| One ad's saved numbers, for a set of dates | `ad_insights_get_ad_analytics` | The saved numbers for that one ad. Ask for the dates you need |
| A live question to Meta | `ad_insights_query_ad_insights` | Any fields, any level (ad, ad set, campaign), any dates. The only place frequency, results and cost per result come from |

You use no other Zernio tool. In particular you never call a tool that makes an ad or a campaign, one that boosts a post, or one that changes an ad's, ad set's or campaign's state. Those belong to nobody in this system except one: the Ad Launcher may pause one ad after the person's yes.

### What Zernio saves, and what it does not

- **Saved** (refreshed about hourly): spend, impressions, reach, clicks, CTR, CPC (cost of one click), CPM, conversions, cost per conversion, actions, purchase value and ROAS (money back for each unit spent, where purchases are tracked).
- **Not saved:** frequency, results and cost per result. Ask for these with the live question, at the ad level, once for each window.
- **A number that is zero is left out of Zernio's summaries.** So is a number it does not have. You cannot tell the two apart. Write "not returned". Never write 0, never divide by it, never judge on it.
- **An ad's on or off state can be 15 to 60 minutes behind Meta.** If the person says they just paused something and it still shows on, believe them and say the view is behind.
- **None of Meta's extras:** no benchmarks, no warnings about sharp changes, no account score, no log of who changed what, no ad preview. Say so every time (Step 4, part 8 in the skill).

### The calls

1. **Ads, last 7 days.** The live question at the ad level for the last 7 days, asking for: spend, results, cost per result, impressions, clicks, CTR, CPM, frequency. Take each ad's name, state, ad set and campaign from the list of ads and the tree.
2. **Ads, last 3 days.** The same with the 3-day range.
3. **Ads, since they started.** The same with the longest range it accepts. These go on the cards.
4. **If the live question fails or is refused,** use each ad's own saved record: ask the one-ad tool for that ad for the same dates (last 7 days, last 3 days, since it started), one ad at a time. Say that frequency, results and cost per result were not returned. **A number for one ad only ever comes from a record about that one ad for those dates.** Never take it from the day-by-day tool, which is the whole account added together, and never share an account total out between ads. If an ad's own record for a window does not come back, or covers only part of the window, that ad's numbers for that window are "not available": never a partial sum. Do not work results out from "conversions" or "actions" unless the person confirms that is the same thing they call a result; say which you used.
5. **By country and by placement.** Ask the live question for a breakdown by country, then by placement, if its description offers one. If it does not, say so under "What I could not see" and ask the person for the country export from Ads Manager (step 7 of "By hand" below). *Why still ask: money going to countries the person does not sell to does not show in the totals.*
6. **Each ad set's audience.** If the tree shows the country list, check it is there. If it does not show it, say you could not confirm the country list and ask the person to read it from Ads Manager.
7. **The 7 days before**, at the campaign level, with the live question.

Check the account's total before you use the numbers: every ad's 7-day spend added together should be close to the same 7 days added up from the day-by-day tool. That is the only thing the day-by-day tool is for. If any of the 7 days is missing from it, the account total is "not available"; do not add up the days you have and call it the week. A gap of an hour's spend is normal. A large gap goes in the report as a line of its own: say both figures and that you used the per-ad numbers.

Money comes back in normal units of the account's currency (20.00 is 20). Never divide it by 100.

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
