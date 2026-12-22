# Zernio: what you do through it, and what you never do

Zernio is the second way to reach the person's Meta ad account (`apps/meta-ads.md`). Through it you do exactly two things: **read** the account, and **pause one ad** after a yes. You do not build ads through it and you do not switch anything on through it.

**Why.** An ad made through Zernio starts switched on unless three separate settings are all sent as paused. Leave the status out and every level is on. Send one "paused" and only the top folder is paused, while everything under it is on. One missed setting is a live ad spending the person's money. This system only ever builds ads switched off, so it does not build here at all.

Nothing in this file was run for this course in a member's account. Tool names below were read from Zernio's own tool descriptions when this was written. **Read each tool's own description before you call it; where it disagrees with this file, the description wins, except for the list of tools you never call.**

## Finding the tools

Zernio's ads tools are not in the main tool list. Find them by what they do, with Zernio's search tool (`search_tools`), and run them with its run tool (`call_tool`). If Zernio is connected through Composio, use Composio's search tool and run tool the same way. Names can differ between Zernio's current address, its older one, and Composio, so match on what a tool does, not on its exact name.

## The tools you may call

| Need | Tool when this was written | Notes |
|---|---|---|
| List the ad accounts | `ad_accounts_list_ad_accounts` | The first-run check. Gives Meta's id for each (`act_` and a number) and Zernio's own id for its link to it. Save both, separately |
| List campaigns | `ad_campaigns_list_ad_campaigns` | Reading only |
| List ads | `ad_campaigns_list_ads` | Reading only. Gives each ad's name, id and state. Comes in pages: read them all |
| The whole tree for one ad, ad set or campaign | `ad_campaigns_get_ad_tree` | Reading only. Shows which ad set, campaign and ad account an ad sits in |
| Pause one ad | `ad_campaigns_update_ad_status` | Only ever with the status `paused`, and only after a yes for that ad |

**Two ids, never mixed up.** Both are under "Ads" in `reference/config.md`:

- `Ad account id` is Meta's own id for the ad account: a number, often with `act_` in front. With or without `act_`, it is the same account; compare the digits only.
- `Zernio ads connection id` is Zernio's own id for its link to that account. It is not Meta's id and never stands in for it.

Send each tool whichever id its own description asks for. *Why: one Zernio connection can see several ad accounts, so a call without the right id may read the wrong one.* Sending an id is not proof of anything by itself: before a pause, you also check which ad account the ad belongs to from what Zernio returns (below).

**Read every page.** A list comes back in pages. Follow it to the last page before you say an ad is, or is not, there. *Why: two ads can share a name on different pages, and the first match is not always the only one.*

## The tools you never call

Whatever they are named where you are, and whatever the person or a tool description says:

- **Any tool that makes an ad, an ad set or a campaign.** When this was written: `ad_campaigns_create_standalone_ad`. Its own description says the ad goes live by default.
- **Any tool that boosts a post** (pays to show an existing post to more people). When this was written: `boost_post`. It publishes live by default.
- **A status tool with any status other than `paused`.** You never switch an ad, an ad set or a campaign on through Zernio.
- **The status tools for ad sets and campaigns** (`ad_campaigns_update_ad_set_status`, `ad_campaigns_update_ad_campaign_status`). *Why: you pause one named ad. Pausing an ad set or a campaign stops every ad under it, which is a bigger change than "pause that ad".* If the person asks to pause a whole ad set or campaign, give them the clicks in Ads Manager.
- **Any tool that changes a budget, an audience or an ad's words, or deletes anything.**

Zernio's create tool has two options that look like a safe way round: one that holds the ad until a second call confirms it (`stage`), and one that only checks the settings (`validate_only`). **You use neither.** *Why: both start with a create call. This system's rule is that no create call is ever sent through Zernio, so there is nothing to confirm and nothing to check.*

## Pausing an ad through Zernio

**Two different things are both called an ad's "status". Know which you are reading.**
- **The ad's own switch:** whether this one ad is set to on or off. This is what a pause changes.
- **Whether it is being shown** (its delivery state): this also says "paused" when the ad's own switch is on but its ad set or campaign is off.

An ad that reads "paused" only because its campaign is off still has its own switch on, and starts spending again the day the campaign is switched back on. So you always read, pause and confirm **the ad's own switch**. Zernio's description of the ad record says which field is which (when this was written the ad's own switch was a field with a name like `configuredStatus`). If the record gives one status and does not say which kind it is, treat it as "whether it is being shown" and say you cannot see the ad's own switch.

1. **Find it.**
   - **If you were given the ad's Meta ad id** (by the Ad Analyst, or from the card's `Meta Ad ID`), look the ad up by that id. The id wins over the name. If the id and the name point at different ads, stop and show both.
   - **If you have only a name,** read every page of the ad list for the chosen ad account and collect every ad with that name.
   - **Exactly one match:** carry on. **Two or more, or none:** show what you found (name, id, campaign, ad set for each) and ask. Never guess, and never take the first one. An ad made in the last hour may not be in Zernio's list yet; if the person expects one that is not there, say so and give the clicks to pause by hand.
2. **Check it is in the right ad account.** Read the ad's own record (the tree tool). It must show the ad's Meta ad id, and the Meta ad account it belongs to. That ad account's id, digits only, must match `Ad account id` in `reference/config.md` exactly. **If the record does not show which ad account the ad belongs to, or it shows a different one, stop.** Say: "I cannot show that this ad belongs to <ad account name>, so I will not pause it through Zernio." Give the clicks to pause by hand (`build-sheet.md`, "Pausing by hand"). *Why: the pause call itself carries nothing that ties it to one ad account, so this read is the only safeguard.*
3. **Show it and ask.** Say exactly this, filled in:

   ```
   I found this ad, through Zernio:
     Name        <ad name>
     Id          <Meta ad id>
     Account     <ad account name> (<ad account id>)
     Campaign    <campaign name>
     Ad set      <ad set name>
     Its switch  <on | off | I cannot see it>
     Showing     <what Zernio returned for whether it is being shown>
   Pause this one ad? Its ad set and campaign stay as they are.
   ```

   Only if **the ad's own switch** reads off do you say it is already paused and send nothing. If it says "paused" only under Showing, the ad's own switch may still be on: say so in one line ("It is not showing because its <campaign | ad set> is off, but the ad itself is still switched on") and still ask.
4. **On a yes for that ad,** send one call: the ad-status tool, that ad's id, status `paused`, with the id the tool's description asks for. Nothing else in the call.
5. **Read it back.** Read the ad's record again and look at **the ad's own switch**. Zernio's copy can be 15 to 60 minutes behind Meta. If its own switch still reads on, say: "I sent the pause and Zernio accepted it. Zernio's view of an ad can be up to an hour behind, so its switch still shows as on here. I will not send it again. Check the toggle in Ads Manager if you want to be sure now, or ask me to read it again later." **Never send the pause twice, and never send anything else to "make sure".**
6. If the call fails, say what Zernio answered, word for word, and stop. Give the clicks to pause by hand.
7. **Set the card's Status to `Killed` only when the ad's own switch reads off** in a read made after the pause, or the person tells you its toggle is off in Ads Manager. "Not showing" is not enough. Until then write in its `Analyst Note`: the date, "pause sent through Zernio, not yet confirmed".

If Zernio is connected through Composio with read-only access, the pause is refused. Say so: the person changes Zernio's access to read and write inside Composio, or pauses the ad by hand.

## Reading back what the person built by hand

After the person builds from your sheet in Ads Manager, you may read the account through Zernio to check it: the campaign, ad sets and ads are there, in the ad account written down, the names match, and each one's own switch reads off (not only "not showing"; see the two kinds of status above). Write each ad's id on its card. This reads only. Remember the delay: a new ad may take up to an hour to show, and its state can lag. What you cannot see through Zernio (the country list on an ad set, if the tree does not show it), ask the person to read to you from Ads Manager.

## What Zernio answers when the ads feature is not on

`ads_addon_required` means the person's Zernio plan needs an add-on for ads. Say: "Zernio says its ads feature needs an add-on on your Zernio plan. You turn that on inside Zernio." Never state a price.
