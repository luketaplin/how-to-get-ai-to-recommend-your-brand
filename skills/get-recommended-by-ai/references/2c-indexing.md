# 2c. Get indexed by Google and Bing

**The point:** make sure both search engines know every page exists. ChatGPT and Copilot lean on Bing.

**You'll end with:** the site verified in both tools, sitemaps submitted, IndexNow working, and a weekly view of what's indexed.

## What it is
Getting pages into the search indexes AI assistants read from when they answer.

## Why it matters
(As of December 2026.) An assistant can't cite a page its search engine hasn't indexed. Google tends to be quick. Bing can be slow for new sites, and Bing is the one ChatGPT and Copilot lean on, so a page can be on Google for weeks and still invisible to ChatGPT.

## How to do it
1. **Google Search Console** (search.google.com/search-console): add the site (a Domain property needs a DNS record; a URL-prefix property can use an HTML file or meta tag), then submit the sitemap.
2. **Bing Webmaster Tools** (bing.com/webmasters): add the site. It can import straight from Search Console. Submit the sitemap.
3. **IndexNow:** generate a key, host it as `yourbrand.com/<key>.txt`, then ping `api.indexnow.org` whenever a page is added or changed. Bing and several other engines share pings. Many hosts and CDNs (Cloudflare, Wix, some WordPress plugins) can do this automatically. `scripts/indexnow.mjs` pings every URL in a sitemap.
4. **Request indexing** for the most important pages: URL Inspection in Search Console, URL Submission in Bing.
5. **Check weekly:** which pages each engine has indexed, and the last crawl date for each important page. A page stuck at "Discovered but not crawled" in Bing needs more links from places Bing already crawls (see 3a and 3b).

## How we did it
Google had all seven launch pages within five days. Bing had only the homepage for weeks: our comparison page sat at "Discovered but not crawled" from 16 October despite the sitemap, IndexNow pings on several dates and three manual submissions. The homepage alone still ranked first on Bing for "which protein bar has the most leucine" by 1 November.

## Watch out
Ranking first isn't being cited. On 14 November we were Bing's top result for that question (and our datasets held 3 of the other top 7 places), and ChatGPT still didn't name us. Indexing gets you into the race. Steps 3a to 3c help you win it.

Also: search engines answer from the version of the page they last crawled. When Google and Gemini dropped us on 13 November, it was because Google had last crawled an older version of our comparison page. After an important edit, request a recrawl.
