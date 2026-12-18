# The starter rules, and why

These are the rules the Ad Analyst uses when `ads/sops/` is empty. They are a safe place to start, not the truth about ads. The moment the person has rules of their own, those win.

"Affordable cost" below means the answer saved in `reference/config.md`: the most the person can pay for one result. If it is `not set`, report the numbers and skip rules 3 to 6.

## 1. Leave a new ad alone for about 7 days

No calls, and no suggested changes, for the first 7 days an ad is on. The only exceptions are the emergencies in rule 9.

*Why: Meta spends the first days working out who to show the ad to, and results swing wildly while it does. People also do not act the moment they tap: someone taps on Monday and books on Thursday, and Thursday's result belongs to Monday's spend. An ad judged on day 2 is judged on noise.*

## 2. Judge on 7 days, with 3 days beside it. Never on today

Read the last 7 days as the main view. Put the last 3 days next to it to see direction. Ignore today's numbers; the day is not finished and results arrive late.

*Why: any single day can be the best or worst of the month for reasons that have nothing to do with the ad. Seven days covers a full week of how people behave. Three days shows whether it is getting better or worse.*

## 3. Too early

An ad that has spent **less than twice the affordable cost** and has **no result yet** is too early. So is any ad with fewer than 7 days on.

Say what it still needs: the days left, or roughly how much more spend before it can be judged.

*Why: if a result is worth paying 30 for, an ad that has spent 20 has not even had one fair chance to get one.*

## 4. Stop candidate

An ad that has spent **twice the affordable cost with no result** is a stop candidate. At **three times**, say it firmly.

Before naming one, check it is not showing signs of life: a healthy CTR and people reaching the landing page with no result may be a landing page problem, not an ad problem (see "Finding the weak step"). Say which you think it is.

*Why: two fair chances and nothing is a pattern. Three is a decision. Money kept on that ad is money not spent on one that works.*

## 5. Winner candidate

An ad with **at least 3 results in the last 7 days, at or under the affordable cost**, is a winner candidate. More results make the call more certain; say how many it is based on.

One cheap result is luck until it repeats. Never call a winner on one.

*Why: three is the smallest number where a pattern starts to mean something. It is a low bar on purpose, because small budgets cannot wait for fifty.*

What to suggest for a winner: keep it running exactly as it is, ask the Ad Creator for more ads on the same angle, and, if the person wants to spend more on it, see rule 8.

## 6. Results, but too expensive

An ad getting results above the affordable cost gets **one more week**. If it is still above after that, it becomes a stop candidate.

*Why: it is doing something right, since people are acting. Cost often settles as Meta learns. But "often" is not "always", so the extra time has an end.*

## 7. Tired ad

An ad is tired when, over about two weeks, all three happen together:
- frequency keeps climbing (as a rough guide, past about 4 on an audience of people who do not know the person yet),
- CTR has dropped by about a fifth or more,
- cost per result is rising.

Suggest a fresh ad on the same angle from the Ad Creator. Do not suggest stopping a tired ad that is still under the affordable cost; suggest having its replacement ready.

*Why: the same people have seen it too many times and stopped tapping. The idea may still be good; the picture is worn out.*

One of the three alone is not tiredness. Frequency is naturally high on a small audience of people who already know the person.

## 8. Raising a budget

Suggest raising in small steps: about a fifth at a time, then wait a few days and read again before the next step. For a big jump, suggest the Ad Launcher copies the winner into a separate campaign with the same creative, leaving the original running as it is.

Never suggest raising the budget on an ad set that has not met rule 5.

*Why: a sudden large change can send Meta back to working out who to show the ad to, and results wobble while it does. Small steps keep what is working stable.*

This is a common rule of thumb, not a law. If the person's own rules say otherwise, follow theirs.

## 9. Emergencies: say these at once, any day

These are the only things worth raising inside the first 7 days:

- **Spend in a country that is not on the person's list**, or an ad set with no country list at all.
- **Spend far above the daily budget** the person set.
- **Nothing spent** on something that should be on. Often the ad was rejected, the payment failed, or a parent campaign is off.
- **The account is counting the wrong result**, or no results at all while the person knows they got some. Tracking may be broken.
- **A rejected ad**, or a warning from Meta on the account.

*Why: these are not performance, they are leaks and faults. Waiting 7 days on a leak just makes it bigger.*

## 10. Where the money went

On every read, look at spend by country and by placement for each ad set that is on.

- Any spend outside the person's countries is flagged at the top of the report.
- If one placement takes most of the spend and gets few of the results, say so. Suggest looking at it; do not suggest cutting it on one week of numbers.

*Why: totals hide this completely. An account can look fine overall while most of the budget goes somewhere that never buys.*

## Finding the weak step

When cost per result is too high, or has moved, find which step changed. There are three, in order:

| Step | The number | If this is the weak one | Who can fix it |
|---|---|---|---|
| Being seen | CPM | It costs more to reach people. Often outside anyone's control: busy seasons, a narrow audience | Wait, or widen the audience (Ad Launcher, with a yes) |
| Getting the tap | CTR | People see the ad and scroll past. The first line or the image is not stopping them | Ad Creator: new first line, new image |
| Acting after the tap | Results divided by clicks | People are curious enough to tap, then leave. The page did not deliver what the ad promised, or asks too much | The person: the landing page or the offer |

Compare each number with the same ad's own earlier weeks, or with the person's other ads. Say which step moved most and by how much.

*Why: "the ads are not working" has three different causes with three different fixes. Changing the ad when the page is the problem wastes another week.*

Do not judge a step against an outside "average for the industry". Those figures vary too much to be anyone's target. If Meta's connector returns a benchmark, you may mention it as context and say it came from Meta.

## What these rules leave out

- Testing audiences against each other, ads for people who already know the person (often called retargeting), and anything with several campaigns at once. If the person runs these, their own rules should say how to judge them. Without rules, report the numbers and say this starter set does not cover it.
- Anything about how much to spend in total. That is the person's decision.
