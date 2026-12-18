# Connect Meta Ads

## What it is for
Meta's own official Ads connector. It lets your agents see your Facebook and Instagram ad account from inside your AI app. The Ad Launcher uses it to build ads (always switched off first). The Ad Analyst uses it to read what you spent and what you got. The Ad Researcher can use it to search the public Meta Ad Library.

**Words used here.** *Meta* is the company that owns Facebook and Instagram. An *ad account* is where your ads and your billing live. *Ads Manager* is Meta's own website for running ads.

## What you do
1. You need a Facebook login with an ad account and a Facebook Page. If you have never run an ad, set those up first at https://business.facebook.com and add your payment method there yourself. Your agent never sees or types card details.
2. Open your AI app's settings and find **Connectors**. Find **Meta Ads** in the list and click **Connect**. If it is not in the list, your app does not have Meta's connector yet: tell your agent, and it works by hand in the meantime (you paste Ad Library links, it writes a build sheet you enter in Ads Manager, you paste your numbers).
3. A Facebook page opens in your browser. Sign in with your own Facebook login, tick the ad account and Page you want your agents to see, and approve.
4. Type: **connect Meta Ads**

Your AI app never sees your password. You sign in on Facebook's own page.

## How the agent checks it
It lists your ad accounts and shows them to you by name. It changes nothing and creates nothing. If you have more than one, it asks which one to use. It then looks up the Facebook Page and Instagram account linked to that ad account and shows you those by name too.

If the check fails, the agent says so in one line, writes `no` in `reference/config.md`, and tells you what still works without it:
- The Ad Launcher writes the full build sheet (every setting, every ad's words, in the order Ads Manager asks for them) and you enter it by hand.
- The Ad Analyst does the same read from numbers you export or type from Ads Manager.

## What gets written down
In `reference/config.md`:
- under "Apps connected": `Meta Ads (ad library, launching, results): yes`
- under "Ads": the ad account's name and id, the Facebook Page, the Instagram account, and the currency

## More
How ads are built is in the `noeai-ad-launcher` skill. How they are read is in the `noeai-ad-analyst` skill. Nothing is built, switched on, switched off or changed without your yes for that specific thing. Your agents never open Ads Manager in a browser and click for you: Meta restricts accounts it sees being driven by automation, and a restricted ad account is hard to get back.
