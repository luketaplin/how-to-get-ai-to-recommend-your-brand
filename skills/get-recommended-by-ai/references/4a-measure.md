# 4a. Measure every week, and read the results

**The point:** rerun the questions weekly and log every change, so you can explain what happened.

**You'll end with:** a weekly record in `tracking-log.csv`, a `changelog.md`, dated screenshots, and a short weekly readout.

## What it is
A weekly check of the question set, plus a changelog with one dated line for every change made to the site, dataset, listings or off-site copies.

## Why it matters
Without a record you can't tell what worked. AI answers move around, search engines recrawl at their own pace, and wins can disappear. The log tells you why.

## How to do it
1. **Same day each week**, rerun every question twice, exactly as in the baseline (1b): signed out in a private window, search on, typed, same wording. If Claude can control a browser, it can run these for you. For local businesses, note where you were.
2. **Log each run** in the tracking sheet, including the sources cited.
3. **Write a changelog line** for every change, however small: date, what changed, where.
4. **Check the search tools:** indexed pages, last-crawl dates and impressions in Google Search Console and Bing Webmaster Tools; Bing's AI performance report for Copilot citations.
5. **Check Gemini and Google AI Overviews** for the main wordings, signed out (they personalise). Check Perplexity: it searches live, so it's often the first to react.
6. **Screenshot** every win and every interesting miss, named by date and what it shows (`2026-11-20-chatgpt-q8-names-brand.jpg`).
7. **Change one thing at a time** where you can. Treat renames (products, URLs, the brand) as big changes: they reset what engines know.

## Reading the results
When the user brings a log (theirs or from this skill), sort every "named" result into one of three bins before drawing conclusions:

| Bin | What goes in it | What to do |
|---|---|---|
| **Counts** | Logged out, search on, a test question, named in both runs (or in two weeks running) | Report it as a win. Note the cited source: that's what's working |
| **Unconfirmed** | Named in one run only, or only once | Rerun twice next week before claiming it |
| **Discount** | Signed in, personalised, a different wording from the question set, or a control question | Don't count it. A "win" on a control question usually means personalisation or a fluke |

Then look for these patterns:
- **Cited but not named.** Your data or page is being used but someone else is recommended. Check your own row and page are as strong and well-sourced as the others (3a).
- **A competitor's dataset or page is cited every week.** Read it. Is your product in it, with the right figures? If not, ask the owner to add or correct it, with a source. Then publish your own better-sourced, broader dataset (3a); don't attack theirs.
- **A win that disappears.** Check the last-crawl date of the source page. Engines answer from the version they last saw. Request a recrawl.
- **Named by Google or Gemini but not ChatGPT.** Probably a Bing indexing gap (2c).
- **A question that keeps losing for 4+ weeks.** Go back to 1a: does your number really win this question? If a competitor genuinely beats you on it, pick a narrower question you do win, or change the angle (for example a different audience, or a fairer basis such as per serving instead of per 100 g).
- **Too many changes on one day.** Say plainly that results can't be pinned on one change, and stagger the next ones.
- **Missing runs.** If questions were skipped or asked once, say so and keep conclusions modest.

End the readout with: what counts so far against the target, what's unconfirmed, the likely cause of the biggest gap, and no more than three things to do next week.

## How we did it
| Check | ChatGPT |
|---|---|
| Baseline, 15 Oct | 0 of 15 |
| Week 1, 25 Oct | 0 of 15 |
| Week 2, 1 Nov | 0 of 15 (first mentions on Google AI Overview and Gemini) |
| Week 5, 20 Nov | 1 of 15 (2 of 30 runs), via the GitHub dataset |

The changelog explained our biggest wobble. Google and Gemini dropped us on 13 November. Search Console showed Google had last crawled our comparison page on 1 November, an older version that put Leucent third. The AI followed the page Google had, not the page we had.

Some of our early Gemini wins came from a signed-in account on the experimenter's own device. We kept them out of the official count.

## Watch out
We often changed lots of things on one day, so we couldn't pin later results on any single change.
