# UGC Breakouts paywall v2: notes for Lester

Mock: `paywall.html`, one file that works offline (in the working folder: `index.html` plus `assets/`, joined by `build-single-file.py`). It is a small copy of the app as a free user who has used everything. Tap anything locked and the paywall opens. Switch designs with A / B / C, or open one with `?opt=b#script-limit`.

## The three designs

Same words, plans and prices. The picture on top changes.

- **A. Breakout chart:** one video shoots past the usual ones.
- **B. Video to script:** a breakout next to a finished script. Hook, Say and Film appear one by one.
- **C. Wall of breakouts:** moving wall of videos, dark all the way down.

Order on phones: picture, headline, 3 checks, one quote, plans, button (pinned), more quotes, questions. Desktop: picture and quotes left, plans and button right.

## The six versions

| Opens from | Key | Mock link | Pill | Headline | First check |
|---|---|---|---|---|---|
| 4th search | `searches` | `#search-limit` | 3 of 3 free searches used | Find your next breakout | Find what's breaking out now |
| 4th analysis | `analyses` | `#analysis-limit` | 3 of 3 free analyses used | See why videos blow up | See why each video worked |
| Get more scripts | `scripts` | `#script-limit` | 3 of 3 free scripts used | Get your next script | Get scripts made for your style |
| After the free breakouts | `breakouts` | `#more-breakouts` | Free breakouts end here | See every {term} breakout | Find what's breaking out now |
| A locked saved video | `library` | `#library-lock` | Your saved search | Open all your {term} results | See why each video worked |
| Upgrade button | `upgrade` | `#plans-button` | none | Always know what to film | Find what's breaking out now |

- `{term}` = what she last searched (mock: "lip oil"). The other two checks follow the first.
- Videos, view counts and the script in B are samples.
- Reduced motion on: every picture stands still.

## Closing

X, Esc or a click outside, while Yearly is picked, shows one sheet first: "Not ready for a year?" with Creator monthly ($49). "Not now" closes everything. It shows once per open, and never when Monthly is picked. It is not a discount.

## Plans and button

- Read from the same `plans` prop as today. Pro is picked first, on Yearly. Price shown = yearly price divided by 12.
- "Compare plans" opens a small table.
- Under the button: the amount billed, then "Full refund if it's not for you."
- Button goes to `/checkout?plan={slug}`. In the mock it only shows the slug.
- Keep today's close and checkout-start tracking. Track the monthly sheet too.

## Reviews

- Moves by itself at 24px a second and loops. Swipe or drag any time. Holds on touch or hover and picks up from the same spot 3 seconds after a swipe.
- Pause and next buttons sit beside the title.
- Reduced motion on: no movement, no pause button, cards snap when swiped.
- Five moving quotes, plus one fixed under the checks, credited by role and follower count. No names, photos or stars.

## Sizes

- Under 900px wide: full screen. 900px and up: 980px modal, two columns.
- On short phones the fixed quote is hidden and the plans start below the first screen.

## Open questions

- Analyses on the paid plans: the `plans` prop says "Every breakout open to analyze", but `app.pricing.pro_analyses` is 100. Is there a monthly cap? The compare table says "Every breakout open to analyze".
- Refund wording: the live popup says email support@ugcbreakouts.com within 30 days. The homepage says email dev@igniteamz.com for the latest payment. The mock uses the homepage wording. Which is right?
- Breakout Score: the live popup says 99 means 99x more views. The homepage says it is a score from 0 to 100. The mock uses the homepage wording.
- Locked videos: do they hide the view count today? Is it OK to show views on the paywall?
- "Cancel anytime" was in the 14 Dec mock. It is left out until the cancel steps are confirmed.
