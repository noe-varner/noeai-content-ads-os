# Captions

The caption is the text under the post. It has two jobs: start the DM flow when there is one, and tell search what the video is about. Personality belongs in the video.

## The two shapes

**A. The video asks for a comment keyword** (Instagram)

```
Comment GUIDE and I'll send it over.

How to turn one selfie into a week of ads.
```

CTA line, blank line, SEO line. The CTA is first because it is the one thing you need the viewer to do, and only the top of a caption shows before "more".

**B. The video has no CTA**

```
How to turn one selfie into a week of ads.

Follow @yourhandle for more
```

SEO line, blank line, follow line. Use each channel's own handle from `reference/config.md`; they are often spelled differently.

## The SEO line

One plain sentence, 5 to 12 words, that says what the video teaches or shows. "How to X" or a plain statement. Name the tool and the outcome.

| Good | Bad | Why the bad one fails |
|---|---|---|
| How to build an AI assistant that answers your DMs | This changed everything for me | nobody searches for it |
| 4 prompts that turn one photo into finished ads | Unlock the power of AI ads | brochure words, no topic |

Write it in the person's words from `reference/voice.md`, but plainer than they talk.

## Per channel

| Channel | Shape A (keyword video) | Shape B (no CTA) |
|---|---|---|
| Instagram | CTA line, blank, SEO line | SEO line, blank, follow line |
| TikTok | offer line, blank, SEO line | SEO line, blank, follow line |
| YouTube Shorts | title = SEO line without the full stop, under 100 characters. Description as TikTok | title as left. Description = SEO line, blank, follow line |
| LinkedIn | SEO line only | SEO line only |

**The offer line** stands in for the comment CTA where DM flows do not run. Default: `Link in bio 👉 <what the link is>`, with the name taken from `reference/offer.md`. Words only. Do not paste a link into a TikTok caption or a Shorts description: it is not clickable there.

## Rules that hold everywhere

- **The CTA is what was said in the video.** If the script planned "GUIDE" and they said "PROMPTS", the caption says PROMPTS.
- **No spoken CTA, no comment CTA.** Never add one the video does not ask for. Mention it to the person as an idea for the next video.
- **No hashtags** by default.
- **No income promises**, no dollar result a viewer could read as theirs, no invented numbers or quotes.
- Straight quotes. No placeholders like `<TOPIC>` left in.
- Under 2,200 characters on Instagram.

## Sponsored videos

If a brand paid for the video or gave the product for it, the caption has to say so where it is seen without tapping "more". Put `#ad` at the end of the first line. This is the one hashtag exception. The person also turns on the paid partnership label in the Instagram app; Zernio's docs list an `isPaidPartnership` option, not tested for this course. If the brand's agreement names a hashtag, a tag or a channel, follow the agreement and ask the person for it.

## Showing captions to copy

When the person asks to see each caption per platform, in code blocks, or so they can copy them: one code block per channel, the channel's name above it, only the caption inside, exactly as it will post (line breaks included). YouTube gets two blocks, title and description. Show only the channels this post goes to.

Instagram
```
How to plan a week of content in ten minutes.

Follow @yourhandle for more
```

TikTok
```
How to plan a week of content in ten minutes.

Follow @yourhandle for more
```

YouTube title
```
How to plan a week of content in ten minutes
```

YouTube description
```
How to plan a week of content in ten minutes.

Follow @yourhandle for more
```

LinkedIn
```
How to plan a week of content in ten minutes.
```

*Why code blocks: each has a copy button, so the caption can be pasted by hand into any app without picking up stray text.* This only shows the captions. It schedules nothing.

## When they rewrite your caption

Use their version. Add one line under "Your changes" saying what they changed and the rule it implies, and follow it next time.

## Your changes

(empty)
