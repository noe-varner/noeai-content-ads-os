# Connect Meta Ads

## What it is for
It lets your agents see your Facebook and Instagram ad account from inside your AI app. The Ad Launcher uses it to build ads (always switched off first) and to pause one when you ask. The Ad Analyst uses it to read what you spent and what you got. The Ad Researcher can use it to search the public Meta Ad Library.

There are two ways to connect. You need only one.

- **Way A: Meta's own connector.** Made by Meta. It does everything on this page.
- **Way B: Zernio.** The app you may already post with. It can read your ad numbers and pause an ad. Your agents do not build ads or switch ads on through it.

**Words used here.** *Meta* is the company that owns Facebook and Instagram. An *ad account* is where your ads and your billing live. Its id is a number, often written with `act_` in front; with or without, it is the same account. *Ads Manager* is Meta's own website for running ads. A *connector* is how your AI app talks to another app. Your *ads route* is which of the two ways your agents use; it is written in `reference/config.md`.

## What each way can do

| | Way A: Meta's connector | Way B: Zernio |
|---|---|---|
| Read your spend and results | Yes | Yes |
| Pause one ad, after your yes | Yes | Yes |
| Build ads, switched off | Yes, after your yes | No |
| Switch an ad on | Yes, after a second yes | No |
| Change a budget | Yes, after your yes | No |
| Meta's extras: benchmarks (how you compare with similar advertisers), warnings that a number changed sharply, Meta's score for the account, the log of who changed what, a preview of each ad | Yes | No |
| Search the Meta Ad Library | Yes, once your account has an ad running | No |

*Why your agents do not build through Zernio: an ad made through Zernio starts switched on unless three separate settings are all sent as paused. One missed setting means a live ad spending your money. Your agents only ever build ads switched off, so they build through Meta's connector or hand you a sheet to build from yourself.*

## What you do

**Before either way.** You need a Facebook login with an ad account and a Facebook Page. If you have never run an ad, set those up first at https://business.facebook.com and add your payment method there yourself. Your agent never sees or types card details.

### Way A: Meta's own connector

1. Open your AI app's settings and find **Connectors**. Find **Meta Ads** in the list and click **Connect**. If it is not in the list, add it as a custom connector with the address `https://mcp.facebook.com/ads`. If your app cannot add it at all, tell your agent: you can use Way B, or work by hand in the meantime (you paste Ad Library links, the agent writes a build sheet you enter in Ads Manager, you paste your numbers).
2. A Facebook page opens in your browser. Sign in with your own Facebook login, tick the ad account and Page you want your agents to see, and approve.
3. Type: **connect Meta Ads**

### Way B: Zernio

1. Connect Zernio to your AI app first, if you have not: the steps and the sign-up link are in `apps/zernio.md`. If you connected Zernio through Composio, it must be allowed to **read and write**, or your agent can read your numbers but cannot pause an ad.
2. Type: **connect my ads through Zernio**
3. Your agent asks Zernio for a sign-in link and gives it to you. Open it in your browser, sign in with your own Facebook login, pick your Facebook Page and ad account, and approve. Zernio needs a Facebook Page to do this.
4. Tell your agent you are done. It lists your ad accounts.

Zernio's ads feature can need an add-on on your Zernio plan. If it does, your agent tells you in one line. You turn it on inside Zernio yourself; your agent never does it for you.

Your AI app never sees your password. You sign in on Facebook's own page.

### Things you can type
- **connect Meta Ads**: checks whichever way you connected, and writes it down.
- **connect my ads through Zernio**: starts Way B.
- **which ads connection am I using**: says the route written down, and whether it can be reached right now.
- **switch my ads connection**: changes the route, after checking the new one works.

## How the agent checks it

Every ads agent finds your connection the same way, every time. *Why one rule: if two agents looked in different places, one could say you are connected while the other says you are not.*

1. **Read the route.** Look at `Ads route:` under "Ads" in `reference/config.md`. It says `Meta connector`, `Zernio`, or it is blank.
2. **Find each way's tools.** A tool's exact name changes with how the app was connected, so do not rely on the name alone. The two ways are told apart differently, on purpose:
   - **Meta's connector is recognised by who it belongs to, never by what its tools can do.** *Why: Zernio also has tools that list ad accounts and make campaigns. Judged by what they do, they would look like Meta's, and an ad would get built through the wrong door.* A tool counts as Meta's connector only when all of this is true: it sits in your own tool list as part of a connector your app names as Meta's (for example "Meta Ads"); that connector's address, where your app shows it, is on `mcp.facebook.com` (`https://mcp.facebook.com/ads`); and you did not find it through a search tool or run it through a run tool belonging to Zernio, Composio or any other hub. When this was written its account-listing tool's name ended in `ads_get_ad_accounts`.
   - **Anything reached through Zernio, through Composio, or through a provider you cannot name is never Meta's connector.** It is never used to build an ad, switch one on or change a budget, whatever it offers to do.
   - **If you cannot tell which connector a tool belongs to, stop** before anything that changes the account and say so: "I can see ad tools, but I cannot tell whether they belong to Meta's own connector. Open your AI app's Connectors settings and tell me the name and address of your ads connector." Build nothing until the person answers and it is Meta's.
   - **Zernio:** Zernio's ads tools are not in the main tool list. Find them with Zernio's own search tool (named `search_tools` when this was written) by asking for "ad accounts", and run them with Zernio's run tool (`call_tool`). If Zernio is connected through Composio, use Composio's search tool and run tool the same way. Zernio has two addresses: `https://mcp.zernio.com/v2/mcp` is the current one; the older `https://mcp.zernio.com/mcp` works until March 7, 2027. Tool names can differ between them, so read each tool's own description.
3. **A route is written down and its tools are there:** use it.
4. **A route is written down and its tools are missing:** say exactly which: "Your ads connection is written down as <route>, but I cannot reach <route> in this chat." For reading numbers, if the other way is there, say you are reading through it this one time. For anything that changes the account, stop and ask. Never switch quietly. *Why: the person should always know which door their ad account was reached through.*
5. **No route is written down:** look for both. One found: check it (below) and write it down. Both found: ask once, "You have Meta's connector and Zernio both connected. Which should I use for reading your numbers and pausing? Either way, I only build ads through Meta's connector." Write the answer down. Neither found: say exactly that, "I cannot reach Meta's connector or Zernio's ads tools in this chat", and say what still works by hand.
6. **Zernio is connected but has no ad account in it:** say "Zernio is connected, but no ad account is connected inside it", and offer Way B.

**The check itself.** List the ad accounts and show them by name. Change nothing and create nothing. If there is more than one, ask which to use. Write Meta's own id for the chosen account (a number, often with `act_` in front) as `Ad account id`. One Zernio connection can see several ad accounts, and Zernio also has its own id for its link to each one. That is a different id: write it as `Zernio ads connection id`, never in place of Meta's. Each Zernio call is then sent whichever of the two ids its own description asks for.

**With both connected, the two ways must reach the same ad account.** Compare the account Meta's connector lists with the one Zernio lists by Meta's id, digits only, with any `act_` taken off. They must match exactly; a similar name is not a match. If they differ, say so, show both, and ask the person which ad account is the right one before anything is written down. *Why: a plan read from one account and built in another spends money in the wrong place.* Through Meta's connector, also look up the Facebook Page and Instagram account linked to the ad account and show those by name. Through Zernio, ask the person for the names of their Page and Instagram account.

Through Zernio, the sign-in link in Way B comes from Zernio's tool for connecting an ad account (`connect_ads` when this was written), and the accounts come from its tool for listing them (`ad_accounts_list_ad_accounts`). If Zernio answers `ads_addon_required`, say: "Zernio says its ads feature needs an add-on on your Zernio plan. You turn that on inside Zernio." Never state a price.

**"Which ads connection am I using".** Say the route written down, the ad account's name, whether its tools can be reached now, and whether the other way is also connected. Change nothing.

**"Switch my ads connection".** Check the other way works (the check above). Show the ad account it found. If it is not the same ad account as the one written down, say so and ask before changing anything. Then write the new route down. Nothing in the ad account changes.

**With both connected.** Reading and pausing use the route written down. Building ads, switching ads on and changing budgets only ever go through Meta's connector. *Why: an ad built once through each way would run twice and spend twice.*

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it:
- The Ad Launcher writes the full build sheet (every setting, every ad's words, in the order Ads Manager asks for them) and you enter it by hand.
- The Ad Analyst does the same read from numbers you export or type from Ads Manager.

## What gets written down
In `reference/config.md`:
- under "Apps connected": `Meta Ads (ad library, launching, results): yes, Meta connector`, or `yes, Zernio (results and pausing only)`, or `yes, both`
- under "Ads": `Ads route: Meta connector` or `Ads route: Zernio`; the ad account's name and id; the Facebook Page; the Instagram account; and the currency

## More
How ads are built is in the `noeai-ad-launcher` skill. How they are read is in the `noeai-ad-analyst` skill. Nothing is built, switched on, switched off or changed without your yes for that specific thing. Your agents never open Ads Manager in a browser and click for you: Meta restricts accounts it sees being driven by automation, and a restricted ad account is hard to get back.
