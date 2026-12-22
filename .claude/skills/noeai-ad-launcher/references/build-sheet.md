# The build sheet: launching by hand

Use this when Meta's connector is missing (including when Zernio is the only way into the ad account, because you never build through Zernio), or when it cannot do one part (an upload, a special audience). You write the sheet; the person types it into Ads Manager at https://business.facebook.com . You never open Ads Manager for them.

Write it in the order Ads Manager asks for things, so they can go top to bottom without jumping around. Ads Manager's screens change; if a label below is not on their screen, ask them to paste a screenshot and point them to the nearest one.

Save it as `ads/3-launches/<date>-<campaign name>-by-hand.md`.

## The sheet

```
BUILD SHEET: <campaign name>          <date>

Before you start: press Create in Ads Manager. Leave everything switched OFF until the end.

1. CAMPAIGN
   Goal (objective)         <Leads | Sales | Traffic, only if there is no tracking: see the note under the sheet>
   Name                     <campaign name>
   Budget                   Set on the ad set, not here. Leave the campaign budget switch off.
   Special ad category      None, unless your offer is credit, housing or jobs. If it is, stop and tell me.

2. AD SET  (repeat this block for each ad set)
   Name                     <angle>
   What counts as a result  <the event, for example Lead or Purchase>, using <tracking name>
   Budget                   <amount> a day
   Start                    <date>
   Countries                <each country by name>   Type them one at a time. Do not leave this as Worldwide.
   Age                      <min> and up
   Audience                 Leave Advantage+ audience on
   Leave out                <customer list name | nothing>
   Placements               Leave Advantage+ placements on

3. ADS in this ad set  (repeat for each ad)
   Name                     <card title>
   Facebook Page            <page name>
   Instagram account        <account name>
   Format                   <Single image | Single video>
   Creative                 <file name, and where it is saved>
   Cover (video only)       <the -cover.jpg file beside the video. Upload it as the video's thumbnail when Ads Manager offers to change it>
   Primary text             <full text, ready to paste>
   Headline                 <full text>
   Description              <text | leave empty>
   Button                   <Learn More | Sign Up | ...>
   Website link             <landing link>

4. BEFORE YOU PUBLISH
   [ ] Every ad is switched OFF (the toggle next to its name is grey)
   [ ] The countries show by name on each ad set
   [ ] The budget on each ad set reads <amount> a day
   Then press Publish. Published and switched off means Meta can review it and nothing spends.

5. TELL ME
   The name of each ad as it shows in Ads Manager, and that it is published and off.
   When Meta has approved the ads and you want to start, switch on the campaign, then each ad set, then each ad.
   Total when everything is on: <total> a day.
```

## After they build it

- Write `Campaign` and `Ad Set` on each card from what they tell you. `Meta Ad ID` stays empty unless they give it (it shows in Ads Manager if they add the "Ad ID" column).
- Record that it is built, so it is never built a second time: on the card, an `Analyst Note` line `Built by hand <date>, switched off.`; in the batch's `brief.md`, under that ad, `built: <date>, by hand, switched off, ad <id | not given>`.
- When they say it is on, set Status to `Live` and `Launch Date` to today.
- If the connector is added later, read the account and fill in the ids. With Zernio connected you can do this read straight away (`zernio-route.md`).

## Pausing by hand

Tell them: find the ad in Ads Manager and click the toggle next to its name so it turns grey. That stops it at once. Then you set the card to `Killed` with the date and reason.

## When there is no tracking

Tracking is how Meta knows someone booked or bought after clicking: a small piece of code on the person's site, called the Meta Pixel. Without it Meta cannot count results.

If the person has none, or does not know, say so before the sheet: "Meta cannot count your bookings yet, so it cannot aim for them. Two choices: add the Pixel to your booking page first (their booking tool's help page shows how), or run this test for link clicks and count bookings yourself." If they pick the second, the goal is Traffic, the result is a link click, and the sheet says in its first line that results are counted by hand. Tell the Ad Analyst the same in the launch file.

