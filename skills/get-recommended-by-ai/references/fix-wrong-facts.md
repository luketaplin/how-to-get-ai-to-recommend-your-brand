# Fix what AI says about you

**Use this when:** an assistant states something wrong or out of date about the brand: an old price, closed hours, a discontinued product, a mix-up with another company, a feature you never had.

**You'll end with:** a list of the sources behind the wrong answer, a corrected source page, correction requests, and a weekly check on the specific fact. Templates: `templates/questions.csv`, `templates/tracking-log.csv` (add a `fact_stated` column).

## First, work out where the wrong fact comes from
Assistants get facts from two places, and they're fixed differently:
- **Live search.** Perplexity always searches. ChatGPT, Copilot, Gemini and Google AI Overviews search for most shopping, local and "current" questions. Their answers change once the pages they read change. This is where you can make progress, often within weeks.
- **Training data.** When an assistant answers without searching, it uses what it learned during training, which can be months or years old. Nothing you publish changes this directly. It changes when the model is retrained, and live-search answers usually win for anything time-sensitive.

So ask the question in each assistant and note **which URLs it cites**. If it cites nothing, it's probably answering from training: ask again with "search the web" and see if the answer changes.

## How to do it
1. **Find the sources.** Ask the exact questions people would ask ("How much is [brand]?", "Is [brand] open on Sundays?") in each assistant, twice, logged out. Log the fact stated and every cited URL in a source audit.
2. **Fix your own pages first.** Keep the existing URL (don't delete or move it; assistants and search engines already know it). Put the correct fact in the first sentence, and name the old fact with its date: "Pennywise is free. It cost £4.99 a month until March 2026." Naming the old fact helps engines replace it rather than treat yours as a conflicting claim. Add a visible "last updated" date.
3. **Update the machine-readable versions.** Structured data (price in Offer, hours in openingHoursSpecification), llms.txt, sitemap `lastmod`. Then request a recrawl in Google Search Console and Bing Webmaster Tools, and ping IndexNow.
4. **Fix the listings you control.** App Store and Google Play descriptions, Google Business Profile, Bing Places, Apple Business Connect, Yelp, social bios, marketplace and retailer listings, Wikipedia/Wikidata (through the normal editing process, with sources, not by editing your own page directly).
5. **Ask third-party sites to correct it.** Comparison sites, directories and review sites usually have a corrections address. Send a short, polite request with the correct fact and a link to your page as the source. Keep a list of who you've asked and when.
6. **Publish fresh, dated corroboration.** A short announcement or changelog post ("Pennywise is now free"), a press release if it's real news, an updated dataset row. Recent, consistent sources outweigh one stale one.
7. **Use the feedback buttons.** Thumbs-down the wrong answer in ChatGPT and Perplexity and give the correct fact with your source. It may not change anything quickly, but it costs nothing.
8. **Check weekly** with the same questions, logging the fact stated and the sources. Expect Perplexity to change first, then search-based ChatGPT and Copilot (after Bing recrawls), then Google. Set a target like "states the right price in 8 of 10 runs within four weeks".

## Name clashes
If the assistant describes a different company with your name, the fix is more distinct signals: your full name with the category everywhere ("Clearflow Plumbing, Leeds"), Organization structured data with `sameAs` links to your official profiles, consistent listings, and mentions on trusted sites (see 3a and 3b). Ask "What is [brand] [category]?" in the weekly check.

## Watch out
- Don't create fake "user" posts restating the right fact. The usual rules apply (SKILL.md, The lines).
- Don't redirect or delete the old page. That throws away the URL engines trust and can leave the stale copies elsewhere as the only source.
- Don't promise a date. Training-data answers can lag for a long time; say so up front.

## When a competitor publishes a page about you
"[Competitor] vs [you]" pages are common and assistants cite them.
1. Read it and list every claim about you, with whether it's right, wrong or out of date, and your source.
2. Check your own comparison page against theirs first. If yours is out of date about them, fix it before asking them to fix theirs.
3. Publish your own facts clearly on your own site (the consistency audit helps), so there's a better source to cite.
4. Send a short, factual correction request for anything wrong, with sources. No threats; keep it to facts.
5. Don't respond with a page that attacks them. A sourced, dated, fair comparison with a "we're not neutral" note does more.
