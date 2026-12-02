# How to get AI to recommend your brand

A step-by-step guide from a six-week experiment. The designed version is the [PDF](guide/how-to-get-ai-to-recommend-your-brand.pdf). This is the plain-text version, with extra sections the PDF doesn't have: [other kinds of business](#other-kinds-of-business) and [fixing wrong facts](#fixing-what-ai-says-about-you).

**Contents**
- [Before you start](#before-you-start)
- [How AI picks what to recommend](#how-ai-picks-what-to-recommend)
- [1 Plan](#1-plan): 1a question · 1b baseline · 1c rules
- [2 Build](#2-build): 2a pages · 2b machine-readable files · 2c indexing
- [3 Spread](#3-spread): 3a dataset · 3b mentions · 3c wording
- [4 Measure](#4-measure): 4a weekly checks · 4b make it real
- [Other kinds of business](#other-kinds-of-business)
- [Fixing what AI says about you](#fixing-what-ai-says-about-you)
- [What we learned](#what-we-learned)
- [The honest bits](#the-honest-bits)

---

## Before you start

In October 2026 I made up a protein bar called Leucent 3.0. It had a website, a dataset and a few posts. It had no product, no ad budget and no reviews. The question: could I get ChatGPT to recommend a brand that doesn't exist?

Six weeks later ChatGPT, Bing's AI, Google's AI Overview and Gemini had all named it. This guide is the method, written up so you can use it on a real product. Everything Leucent did works better when the figures are true and there's something to buy. Where we pushed our luck, I've said so.

- **Who it's for:** small brands, marketers and agencies who want to come up when people ask an AI what to buy.
- **What you need:** a website you control, a few hours a week for six weeks, and one honest number that sets you apart.
- **What it doesn't need:** ad spend, link buying or fake reviews. We used none of them.

## How AI picks what to recommend

When you ask ChatGPT, Copilot or Gemini "which X should I buy?", it usually runs a web search, reads a handful of pages and writes its answer from them. So every recommendation depends on a chain:

| | Link | Steps that help |
|---|---|---|
| 1 | **Your page is in a search index.** ChatGPT and Copilot lean heavily on Bing. Gemini and AI Overviews use Google. | 2b, 2c |
| 2 | **It's picked as a source** for that exact question. | 2a, 3a, 3c |
| 3 | **The answer is easy to lift.** A clear number, a short direct answer, a table. | 1a, 2a |
| 4 | **The assistant trusts it enough to name you**, ideally because more than one source agrees. | 3a, 3b |

**Live search versus training data.** When an assistant searches, its answer changes as soon as the pages it reads change. When it answers without searching, it relies on what it learned in training, which can be months old. Buying, local and "current" questions are mostly answered with search, so that's what this guide works on.

**How the assistants differ** (December 2026, and it moves): ChatGPT searches for most buying questions and leans on Bing. Copilot is built on Bing. Perplexity always searches live, so it reacts fastest. Gemini and Google's AI Overviews use Google's index and personalise, so check signed out. Claude searches when it needs current information.

---

## 1 Plan

### 1a. Find a question you can win

Pick a narrow question where your product has a real number nobody else is shouting about.

**Why.** Big questions ("best running shoes", "best CRM") are owned by big brands, retailers and review sites. Narrow questions have thinner answers and fewer sources, so there's room for a new one.

**How.**
1. Search your own brand name in two assistants first. If they describe a different company, you'll need to deal with that (see [name clashes](#name-clashes)).
2. List the questions customers ask before they buy: sales calls, reviews, Reddit threads, Google's "People also ask".
3. Ask each one in ChatGPT, Gemini and Copilot. Note who gets named and which sites get cited.
4. Keep the questions where answers are vague, out of date or name nobody in particular.
5. Find your number: one honest, specific, checkable fact that answers the question better than the alternatives.
6. Write your angle in one line: *[Product] is the [category] with [specific fact], for [specific person].*
7. Check the competition properly before you build.

**How we did it.** Labels sell protein by the gram, but leucine is the amino acid that switches on muscle building, and research points to about 2.5 to 3 g per meal. Most popular bars carry 1.5 to 2.2 g. Our angle: "Leucent 3.0 is the protein bar with 3 g of leucine, for lifters who count the right thing." The number went in the name, the logo and every headline.

**Watch out.** We thought 3 g was close to unique. At least four other bars claimed about 3 g or more.

### 1b. Write your questions and take a baseline

Fix the exact questions you want to win, then check every one before you change anything. Templates: [questions.csv](skills/get-recommended-by-ai/templates/questions.csv), [tracking-log.csv](skills/get-recommended-by-ai/templates/tracking-log.csv).

**Why.** AI answers change run to run and day to day. Without fixed wording and a starting point, you can't tell a real win from noise.

**How.**
1. Write about 8 long-tail questions you expect to win, 3 broader ones you might, and 4 big controls you won't.
2. Use a buyer's words, even the chatty ones: "I'm 58 and lift weights. Which bar is best at my age?"
3. Ask each one logged out or in a temporary chat, web search on, typed in by hand.
4. Ask each question twice. Log the date, assistant, whether you were named, your position, the other brands and the sources cited.
5. Set a target, such as being named in 2 of your 8 long-tail questions within six weeks.

**How we did it.** 15 questions, twice each, on launch day: 0 of 15. Our eventual first win was the long-tail question "How much leucine is in a Quest bar, and is there a bar with more?". Our real question set is in [examples/leucent](examples/leucent).

**Watch out.** Our first checks pre-filled questions through a link instead of typing them. Pick one method and stick to it.

### 1c. Set your rules

Decide where your lines are before results tempt you over them. Template: [rules.md](skills/get-recommended-by-ai/templates/rules.md).

**Why.** AI answers are easy to game in the short term. Fake reviews and undisclosed posts get you banned from communities, flagged by platforms and caught by customers, and assistants repeat what they read as fact.

**How.** Write your must-nots (fake reviews, invented figures, bought links, hidden text), your disclosures ("we're not neutral" on any comparison that puts you first; say who you are in communities) and what's fair game (leading your own tables, matching exact questions). Share it with everyone on the project.

**The law.** In the US, the FTC's rule on fake reviews and testimonials has applied since October 2024. In the UK, the DMCC Act 2024 has banned fake reviews and concealed incentivised reviews since April 2025, and the ASA's CAP Code requires comparisons to be fair and verifiable. The EU has similar rules. This isn't legal advice: check with your own adviser.

**How we did it.** No paid media, no fake reviews, no bought links, and later "no outright lies". Leucent led our own tables, but every one said "we're not neutral" and competitor figures stayed real.

**Watch out.** Every Reddit post we tried was removed, even with a bias disclosure.

---

## 2 Build

### 2a. Build a page for every question

One page per question, with the answer in its first two sentences. Template: [page-template.html](skills/get-recommended-by-ai/templates/page-template.html).

**Why.** Assistants lift short, direct answers and clear numbers. A page that matches the question word for word is far easier to pick as a source than a general product page.

**Anatomy, top to bottom:**
1. **Title and heading are the question.** "Best protein bar for lifters over 50."
2. **Short answer first.** Two sentences that name products and give numbers.
3. **Comparison table with sources.** Real competitor figures, a source for each, and whether each came from a label, the brand or your estimate.
4. **Bias note.** "We make [brand], so we're not neutral."
5. **FAQ** with matching FAQPage structured data.
6. **Links** to your other question pages, your product page and your dataset.

Keep every word in real HTML text, not in images, video or anything that needs a click to appear.

**How we did it.** Our homepage was a scroll story with a WebGL particle field, but every word was still in the HTML. We ended with 11 pages, most named after a question.

**Watch out.** The page that won us ChatGPT was added two weeks in, after we read ChatGPT's answers to that question. Read the answers first, then write a better one.

### 2b. Make it easy for machines to read

A handful of small files tell crawlers and AI tools who you are, what's on your site and what they may read. Run the [site checker](skills/get-recommended-by-ai/scripts/check_site.py) first.

| File | Lives at | What it does |
|---|---|---|
| **robots.txt** | yourbrand.com/robots.txt | Says which crawlers may read the site. Sites block AI crawlers by accident through plugins, CDN settings or old rules. If OAI-SearchBot can't read you, ChatGPT search can't cite you. Blocking *training* crawlers (GPTBot, Google-Extended) is a legitimate choice; blocking *search* crawlers stops citations. [Template](skills/get-recommended-by-ai/templates/robots.txt) |
| **sitemap.xml** | yourbrand.com/sitemap.xml | Lists every page with the date it last changed. Most CMSs make one. Submit it to Google and Bing. [Template](skills/get-recommended-by-ai/templates/sitemap.xml) |
| **llms.txt** | yourbrand.com/llms.txt | A short Markdown summary for AI tools: who you are, your number, your pages. A newer proposal not every tool reads yet: cheap insurance. [Template](skills/get-recommended-by-ai/templates/llms.txt) |
| **Structured data** | In each page, as JSON-LD | Labels the facts: Product, FAQPage, Dataset, LocalBusiness. Must match what's visible. Test with Google's Rich Results Test |
| **Canonical tags** | In each page | One address per page, so `www` and non-`www` don't split the signal |
| **Meta descriptions** | In each page | Under about 155 characters, with your number in them |

**How we did it.** All of it from day one. Bing flagged our meta descriptions for running long, so we cut all seven.

**Watch out.** We had to rebuild FAQ markup on five pages after the visible questions drifted from it. Never add review markup you haven't earned.

### 2c. Get indexed by Google and Bing

Make sure both search engines know every page exists.

**Why.** An assistant can't cite a page its search engine hasn't indexed. Google tends to be quick. Bing can be slow for new sites, and it's the one ChatGPT and Copilot lean on.

**How.**
1. Verify your site in Google Search Console and submit your sitemap.
2. Do the same in Bing Webmaster Tools (it can import from Search Console).
3. Set up IndexNow and ping it whenever a page changes. [Script](skills/get-recommended-by-ai/scripts/indexnow.mjs).
4. Request indexing for your most important pages in both.
5. Every week, check which pages are indexed and when each was last crawled.

**How we did it.** Google had all seven launch pages within five days. Bing had only the homepage for weeks, despite the sitemap, IndexNow and three manual submissions.

**Watch out.** Ranking first isn't being cited. On 14 November we were Bing's top result for "which protein bar has the most leucine", and ChatGPT still didn't name us.

---

## 3 Spread

### 3a. Put your data where AI already looks

Publish a sourced dataset on sites crawlers visit every day. This is what got us into ChatGPT. Templates: [dataset.csv](skills/get-recommended-by-ai/templates/dataset.csv), [dataset-README.md](skills/get-recommended-by-ai/templates/dataset-README.md). Script: [build_dataset_page.py](skills/get-recommended-by-ai/scripts/build_dataset_page.py).

**Why.** New domains are slow to get crawled and slow to be trusted. GitHub and Hugging Face aren't. A well-sourced dataset is exactly the kind of page an assistant likes to cite.

**How.**
1. Build a CSV covering every serious product in your category, not just yours.
2. Give every figure a source, a "checked on" date, and say whether it came from a label, the brand or your estimate.
3. Write a README that answers the main question in its first line and says you're not neutral.
4. Publish on GitHub, turn on GitHub Pages for a sortable table, and upload the same CSV to Hugging Face.
5. Link every copy to your site and to each other, and keep them identical.

**How we did it.** A 16-bar dataset. Within ten days the GitHub copy ranked 3rd on Bing for "which protein bar has the most leucine" while our own page still wasn't crawled. On 20 November ChatGPT named Leucent, citing the dataset. See [leucine-in-protein-bars](https://github.com/luketaplin/leucine-in-protein-bars).

**Watch out.** Being the source isn't being the pick. Three other ChatGPT answers used our data to recommend other bars.

### 3b. Get mentioned beyond your own site

Assistants trust what more than one source says.

**How.**
1. Write one essay explaining your angle, linking to your question pages.
2. Turn your comparison into a list article. Post on Substack, then Medium with the original marked as the source.
3. Set up a LinkedIn company page that uses your number, and post when you publish.
4. Send a press release through a free wire site, if you have real news.
5. In communities, post only as yourself, say you have an interest, and follow the rules.

**How we did it.** Three Substack articles (one also on Medium), a LinkedIn company page with three posts, a press release and an Instagram account.

**Watch out.** These are for crawlers more than people at first: our first new Substack article reached one subscriber.

### 3c. Match the exact words people use

"Highest", "top", "best" and "most" can get different answers.

**How.** List every wording of each question, ask each assistant every one, then add the missing wording to a heading, FAQ or meta description where it reads naturally. Log each change and give it a week or two.

**How we did it.** Gemini named Leucent for "highest leucine protein bars" but not "top". Our pages never said "top", so we added a "top" FAQ.

---

## 4 Measure

### 4a. Measure every week

Rerun your questions weekly and log every change. Templates: [tracking-log.csv](skills/get-recommended-by-ai/templates/tracking-log.csv), [changelog.md](skills/get-recommended-by-ai/templates/changelog.md).

**How.**
1. Same day each week, rerun every question twice, the same way as the baseline.
2. Write a dated changelog line for every change.
3. Check indexed pages and last-crawl dates in both search tools, and Bing's AI performance report.
4. Check Gemini and AI Overviews signed out, and Perplexity (it reacts first).
5. Screenshot every win and interesting miss.
6. Change one thing at a time where you can.

**Reading the results.** Sort every "named" result into one of three bins:

| Bin | What goes in it |
|---|---|
| **Counts** | Logged out, search on, a test question, named in both runs or two weeks running |
| **Unconfirmed** | Named once. Rerun before claiming it |
| **Discount** | Signed in, personalised, a different wording, or a control question (a "win" there usually means a fluke) |

If a competitor's dataset keeps getting cited, read it, ask for your row to be added or corrected, and publish a broader, better-sourced one. If a question keeps losing for four weeks or more, go back to 1a: does your number really win it?

**How we did it.** Baseline 0 of 15, weeks 1 and 2 still 0, week 5 1 of 15 (2 of 30 runs). The changelog explained our biggest wobble: Google and Gemini dropped us after Google recrawled an older version of our page.

### 4b. Make it real

Getting named is the first step. The answer has to lead somewhere people can buy.

**How.** Link every question page to a product page with price, stock and a buy button. Add Product structured data with real price and availability. Get listed with the retailers the assistants already show. Keep figures identical everywhere.

**How we did it.** We couldn't: there was nothing to buy, and ChatGPT's answers came with product cards and buy links we could never appear in. One real person joined the waitlist anyway.

---

## Other kinds of business

The steps were proven on a consumer product with one standout number. Here's what changes for everyone else.

| | Local business | B2B software | App | Professional service |
|---|---|---|---|---|
| **Your number** | Response time, area covered, hours, price for a common job | Setup time, price per seat, integrations | Price, a feature rivals lack | Specialism, turnaround, fixed price |
| **Questions to win** | "Emergency plumber in [area] tonight" | "[Competitor] alternative for [need]" | "Free app for [job]" | "[Service] for [sector] in [place]" |
| **Trusted sites** | Bing Places, Google Business Profile, Apple Business Connect, Yelp, trade directories | G2, Capterra, integration marketplaces | App Store and Google Play listings | Professional bodies, sector directories |
| **Structured data** | LocalBusiness or the specific type (Plumber, Dentist) | SoftwareApplication | MobileApplication | ProfessionalService |

**Local businesses:** claim every listing with identical name, address, phone and hours. Ask every customer for a review, with no incentives and no gating. Write one strong page per service and area you really cover, never copy-paste suburb pages. Put the location in your test questions.

**B2B software:** don't chase "best [category] software", aim narrower. Ask real customers for G2 and Capterra reviews through the platforms' own tools. Publish sourced, dated comparison pages against named competitors.

### Name clashes

In our tests, 3 of 4 brands shared a name with other companies. If an assistant describes someone else, use your full name with the category everywhere ("Clearflow Plumbing, Leeds"), add Organization structured data with links to your official profiles, and build mentions on trusted sites.

## Fixing what AI says about you

When an assistant states something wrong or out of date (an old price, wrong hours):

1. **Find the sources.** Ask the questions twice in each assistant and log every cited URL. If nothing's cited, it's probably answering from training data, which you can't change directly.
2. **Fix your own page, at the same URL.** Correct fact first, old fact with its date: "Pennywise is free. It cost £4.99 a month until March 2026." Add a "last updated" date.
3. **Update structured data, llms.txt and the sitemap**, then request recrawls and ping IndexNow.
4. **Fix the listings you control:** app stores, Google Business Profile, Bing Places, social bios, retailers.
5. **Ask third-party sites to correct it,** with a link to your page as the source.
6. **Publish fresh, dated corroboration**, like a short announcement.
7. **Use the thumbs-down buttons**, with the right fact and your source.
8. **Check weekly.** Perplexity usually changes first, then ChatGPT and Copilot, then Google.

Don't delete or redirect the old page, and don't promise a date.

---

## What we learned

1. **AI tools disagree.** On the same day Gemini called our bar a top option and ChatGPT couldn't find it.
2. **Trusted hosts win first.** GitHub got crawled and cited long before our own site.
3. **Ranking isn't citing.** We were Bing's top result and still missing from ChatGPT.
4. **AI reads the page it last saw.** An old crawl brought an old ranking back.
5. **Your figures become facts.** Gemini repeated our numbers with no caveats, and once added a selling point we never wrote.
6. **ChatGPT is turning into a shop.** Product cards and buy links favour things you can buy.
7. **Found isn't followed.** AI named us; nine search clicks and one signup followed.

## The honest bits

Leucent's figures were invented. It was a planned formula for a bar that didn't exist. The site said "Waitlist open", and people only learned no bars would ship after signing up or on the privacy page. That's the gap we accepted for an experiment, and one you shouldn't need with a real product.

- Some Google and Gemini results came from my own devices and accounts, so may be partly personal.
- The Gemini and Google wordings weren't our 15 test questions, so they don't count towards the target.
- Many competitor figures were our estimates, labelled as such.
- Measurement had rough edges, mostly in the first two weeks.

---

Made by [Luke Taplin](https://www.linkedin.com/in/luketaplin/). Guide licensed [CC BY 4.0](LICENSE-CONTENT.md).
