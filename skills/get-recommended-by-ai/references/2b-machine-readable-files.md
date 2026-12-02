# 2b. Make it easy for machines to read

**The point:** a handful of small files tell crawlers and AI tools who you are, what's on the site and what they may read.

**You'll end with:** robots.txt, sitemap.xml, llms.txt, structured data, canonical tags and short meta descriptions. Templates in `templates/`. Run `scripts/check_site.py` first to see what's missing.

Visitors never see these files. Crawlers read them first. They're an afternoon's work and help every other step.

## robots.txt
- **Lives at:** `yourbrand.com/robots.txt`
- **What:** a plain-text file telling crawlers which parts of the site they may read.
- **Why:** sites block AI crawlers by accident, through a security plugin, a CDN "block AI bots" toggle (Cloudflare has one) or an old rule. If OpenAI's search crawler can't read the site, ChatGPT search can't cite it.
- **How:** allow everyone, then name the crawlers that matter and allow them explicitly, and point to the sitemap. Check for `Disallow: /` under any AI user agent. Also check CDN or hosting settings, which can block bots before robots.txt is ever read.
- **Crawlers worth naming** (as of December 2026; names change, so check each company's docs): OAI-SearchBot and ChatGPT-User (ChatGPT search and browsing), GPTBot (OpenAI training), Bingbot (Bing, Copilot, and much of ChatGPT search), Googlebot, Google-Extended (Gemini training), PerplexityBot, ClaudeBot and Claude-SearchBot, Applebot.
- **Note:** blocking training crawlers (GPTBot, Google-Extended) is a legitimate choice some brands make. Blocking *search* crawlers (OAI-SearchBot, Bingbot, PerplexityBot) stops you being cited. Explain the difference and let the user decide.

## sitemap.xml
- **Lives at:** `yourbrand.com/sitemap.xml`
- **What:** a list of every page with the date it last changed.
- **Why:** new sites have few links pointing at them, so crawlers find pages slowly. A sitemap hands over the full list, and honest dates say what to recrawl.
- **How:** WordPress, Shopify, Squarespace and Wix generate one. Otherwise write it by hand. Submit it in Google Search Console and Bing Webmaster Tools. Update `lastmod` only when a page really changes.

## llms.txt
- **Lives at:** `yourbrand.com/llms.txt`
- **What:** a short Markdown summary of the site for AI tools: who you are, your main figures, your main pages with one line each.
- **Why:** it puts facts and pages in one clean place. It's a newer proposal (llmstxt.org) and not every AI tool reads it yet, so treat it as cheap insurance, not a lever.
- **How:** an H1 with the brand name, a `>` blockquote paragraph with the product, the number and how to buy, then `## Pages` with a link and one line per page. Only facts the user has confirmed.

## Structured data (JSON-LD)
- **Lives in:** a `<script type="application/ld+json">` block in each page.
- **What:** schema.org labels for the facts on a page: Product, FAQPage, Dataset, Organization.
- **Why:** Google and Bing use it to read facts without guessing. FAQ markup that matches the visible FAQ makes answers easy to lift.
- **How:** add the block, keep it identical to what's visible, then test with Google's Rich Results Test and validator.schema.org. Product markup can include price and availability (Offer) once the product is on sale. Never add Review or AggregateRating markup that isn't backed by real reviews.

## Canonical tags and meta descriptions
- **Canonical:** `<link rel="canonical" href="https://yourbrand.com/page">` on every page, so `www` and non-`www`, or tracking-parameter versions, don't split the signal.
- **Meta description:** under about 155 characters, with the number in it. Bing Webmaster Tools flags longer ones.

## How we did it
All of it from day one. Our llms.txt opened with one paragraph: the bar, the 3 g figure, the full nutrition panel, the flavours and the waitlist link, then a line per page. Bing flagged our meta descriptions for running over 155 characters, so we cut all seven.

## Watch out
Structured data has to match what's visible. We had to rebuild the FAQ markup on five pages after the visible questions drifted from it.
