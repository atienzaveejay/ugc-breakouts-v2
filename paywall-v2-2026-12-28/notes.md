# UGC Breakouts paywall v2: notes for Lester

Mock: `paywall.html`, one file that works offline. (In the working folder it is `index.html` plus `assets/`, joined by `build-single-file.py`.) It is a small copy of the app as a free user who has used every free search, analysis and script. Tap anything locked and the matching paywall opens. The list on the left (a menu on top on phones) jumps to each of the six places. Plans, prices and checkout links are the same as live.

## What changed on 29 Dec

- About half the words: 176 shown on the whole paywall on average, down from 351.
- Phones now go: headline and video, plans, reviews, questions. Plans used to be at the bottom.
- Removed: the line under the headline, "The hook" row, the logo, and the "who it's for" line and feature list on each plan.
- "Not now" is now an X (still labelled "Not now" for screen readers).
- Each plan is one row. "Compare plans" opens a small table with the rest.
- Each review is one unbroken piece of the reply. "…" marks a cut mid-sentence.
- Questions start closed and open one at a time.

## The six versions

All text sits in `VIEWS`. `{term}` = what she last searched or picked (mock: "lip oil"). The `#` links only exist in the mock.

| Opens from | `VIEWS` key | Mock link | Pill | Headline | Picture |
|---|---|---|---|---|---|
| 4th search | `searches` | `#search-limit` | 3 of 3 free searches used | 3.4K followers, 654K views. See why it worked. | 1 video. Rows: Why it worked, Your script |
| 4th analysis | `analyses` | `#analysis-limit` | 3 of 3 free analyses used | What made this one hit 654K views? | 1 video. Rows: Why it worked, What to film |
| Get more scripts | `scripts` | `#script-limit` | 3 of 3 free scripts used | Your {term} script is next. | 1 video. Rows: What to say, Shot checklist |
| After the free breakouts | `breakouts` | `#more-breakouts` | Free breakouts end here | See every {term} breakout. | 3 videos, 2 locked |
| A locked saved video | `library` | `#library-lock` | Your saved search | Open all your {term} results. | 3 videos, 2 locked |
| Upgrade button | `upgrade` | `#plans-button` | none | Know what to film before you hit record. | 1 video. Rows: Why it worked, Your script |

`breakouts` replaces today's `videos`. `library` and `upgrade` are new. Old `?reason=` links still open the right version.

## Headline

Used on a search limit: **3.4K followers, 654K views. See why it worked.**

Alternates:
1. Camera's out. Still no idea what to film?
2. Why did this one take off?

## The top section

- The numbers, photo and handle come from a real breakout. Template: `{followers} followers, {views} views. See why it worked.`
- Which breakout: the one she tapped. If she hit a search or script limit, use the breakout from her last search with the most views per follower.
- Only use this headline when views are at least 10x followers. Otherwise use alternate 2 with the same card.
- The locked rows are grey bars. Don't send the locked text to the browser.
- Keep "Not affiliated with us" under the card.
- Tapping a locked row or video scrolls to the plans.
- `3-spots.html` shows the three places in the page before the paywall side by side: Home out of scripts, Breakouts after 2 loads, Library locked results. The same three are inside the mock (close the paywall to see them).

## Plans and button

- Read from the same `plans` prop as today. Pro is picked first and shows "Most popular" (`popular: true`).
- Yearly shows the monthly price struck through, then the yearly price divided by 12.
- Row text: "{searches} searches, {scripts} scripts a month". The compare table has searches, scripts and the three Creator features ("Your Library" is the short form).
- Under the button: the amount billed, then "Full refund if it's not for you."
- Button goes to `/checkout?plan={slug}`. In the mock it only shows the slug.
- X, Esc and a click outside all close it. Keep today's close and checkout-start tracking.
- Reopening starts fresh: compare table and questions closed. The picked plan stays.

## Reviews

- Moves by itself at 24px a second and loops. Swipe or drag any time. Holds on touch or hover and picks up from the same spot 3 seconds after a swipe.
- Pause and next buttons sit beside the title.
- Reduced motion on: no movement, no pause button, cards snap when swiped.
- Six quotes, credited by role and follower count. No names, photos or stars.

## Sizes

- Under 900px wide: full screen. Button and price stay pinned at the bottom.
- 900px and up: 980px modal, up to 700px tall, two columns. Left: headline, video, reviews, questions. Right: plans and button.
- Checked on 320, 360, 390 and 430 wide phones, a 390x664 screen (Safari with its bars showing) and a 1280x800 desktop. On 390x664 the headline, video, Pro plan and button fit on the first screen.
- Type sizes: 13, 15, 17, 20, 32 and 36px (the headline drops to 28px under 350px wide). Colors and sizes are CSS variables at the top of the file.

## Open questions

- Refund wording: the live popup says email support@ugcbreakouts.com within 30 days. The homepage says email dev@igniteamz.com for the latest payment. The mock uses the homepage wording. Which is right?
- Breakout Score: the live popup says 99 means 99x more views. The homepage says it is a score from 0 to 100. The mock uses the homepage wording.
- Locked videos hide their view count today. OK to show followers and views on the paywall?
- "Cancel anytime" was in the 14 Dec mock. It is left out until the cancel steps are confirmed.
