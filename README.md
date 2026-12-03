# How to get AI to recommend your brand

I made up a protein bar to see if ChatGPT would recommend it. Six weeks later ChatGPT, Gemini, Bing's AI and Google's AI Overview had all named it. No product, no ad spend, no reviews.

This repo is the method, written up so you can use it on a real product: a step-by-step guide, templates, scripts, and a **Claude skill** that walks you through it and does the work alongside you.

## The results

| | |
|---|---|
| **ChatGPT** | Named Leucent 3.0 in both runs of "How much leucine is in a Quest bar, and is there a bar with more?" (20 Nov). Its source was the GitHub dataset, not the website. Used our data in answers to 4 of 15 questions |
| **Bing AI** | Ranked it 2nd for "top high leucine protein bars" and called it one of "the highest-leucine protein bars currently available" |
| **Copilot** | 15 AI citations of the site in Bing Webmaster Tools |
| **Google AI Overview** | Listed it first for "highest leucine protein bars" (1 Nov) |
| **Gemini** | Put it top of its table, including on a brand-new account |
| **Bing search** | #1 for "which protein bar has the most leucine"; 4 of the top 7 results were ours |
| **Spend** | £0. Reviews: 0. Bought links: 0 |

The target was being named in 2 of 8 niche ChatGPT questions. We got 1. The full record, including what didn't work, is in [examples/leucent](examples/leucent).

## What's here

| | |
|---|---|
| [**The guide (PDF)**](guide/how-to-get-ai-to-recommend-your-brand.pdf) | 30 pages, designed. Four parts, eleven steps, each with what, why, how, our example and the traps |
| [**GUIDE.md**](GUIDE.md) | The same method as plain text, plus sections for local businesses, B2B software and fixing wrong facts |
| [**CHECKLIST.md**](CHECKLIST.md) | Six weeks on one page. Copy it into an issue and tick it off |
| [**The Claude skill**](skills/get-recommended-by-ai) | Claude walks you through the steps for your brand and produces the files |
| [**Templates**](skills/get-recommended-by-ai/templates) | Question set, tracking log, changelog, rules, facts sheet, six-week plan, robots.txt, sitemap, llms.txt, question page, dataset and README |
| [**Scripts**](skills/get-recommended-by-ai/scripts) | Site checker, dataset page builder, IndexNow ping |
| [**examples/leucent**](examples/leucent) | Our real question set, tracking logs, timeline and site files |
| [**guide/source**](guide/source) | The code that builds the PDF, if you want to fork the design |

## The method in one minute

AI assistants answer "which X should I buy?" by searching the web and writing from a handful of pages. To get named you need all four links in the chain:

1. **Indexed.** Your pages are in Bing (ChatGPT and Copilot lean on it) and Google (Gemini and AI Overviews).
2. **Picked.** You have a page that matches the exact question, on a site the engine trusts.
3. **Easy to lift.** A clear number, a two-sentence answer, a table.
4. **Trusted.** More than one source says the same thing.

The steps:

| | Plan | Build | Spread | Measure |
|---|---|---|---|---|
| **a** | Find a question you can win | A page for every question | Publish your data on GitHub and Hugging Face | Rerun your questions weekly |
| **b** | Write fixed questions, take a baseline | robots.txt, sitemap, llms.txt, structured data | Get mentioned on a few crawled sites | Make sure the answer leads somewhere to buy |
| **c** | Set your rules | Get indexed by Bing and Google | Match every wording people use | |

The single biggest lever for us was **3a**: a sourced dataset on GitHub got cited by ChatGPT long before our own site did.

## Use the Claude skill

The skill turns the guide into a working session. Give Claude your brand and website, and it starts with a full audit: can AI read your site, where your own pages contradict each other, and what competitors and directories say about you. Then it lists what it can help with, lays out a two-week plan saying who does what, and offers to take you through it one step at a time, making the files as you go. If Claude can control a browser, it can also check what ChatGPT, Perplexity and Gemini say about you in a signed-out session. Along the way it finds your angle, writes your question set, audits your site (including where your own pages contradict each other), drafts question pages and site files, builds your dataset, and reads your weekly results. It also pushes back on fake reviews and undisclosed posts, and explains why they backfire.

**Claude Code**
```bash
/plugin marketplace add luketaplin/how-to-get-ai-to-recommend-your-brand
/plugin install get-recommended-by-ai@how-to-get-ai-to-recommend-your-brand
```
Or copy the folder yourself:
```bash
git clone https://github.com/luketaplin/how-to-get-ai-to-recommend-your-brand
cp -r how-to-get-ai-to-recommend-your-brand/skills/get-recommended-by-ai ~/.claude/skills/
```

**Claude.ai**
Download [`dist/get-recommended-by-ai.skill`](dist/get-recommended-by-ai.skill) and add it from the Skills section of your Claude settings.

Then ask something like:
- "We sell handmade leather dog collars and ChatGPT never mentions us. Where do we start?"
- "Check whether ourbrand.com is blocking ChatGPT or Perplexity."
- "Perplexity says our cafe closes at 5pm. We're open till 9. How do we fix it?"
- "Here are four weeks of results. Is anything working?"
- "Our site is in Dutch, French and English. Does that matter for AI answers?"

## Run the site checker on its own

```bash
python3 skills/get-recommended-by-ai/scripts/check_site.py https://yourbrand.com
```

It checks robots.txt for blocked AI crawlers (including partial blocks), fetches your homepage as ChatGPT's, Bing's and Perplexity's crawlers to catch firewall blocks, and checks your sitemap, llms.txt, structured data, canonical tags and meta descriptions. Python 3 only, no installs.

## The rules we kept

No paid media, no fake reviews, no bought links, no outright lies. We put ourselves first on our own tables, but every one said "we're not neutral" and every competitor figure was real. Fake reviews are also illegal in the US (FTC, since October 2024) and the UK (DMCC Act, since April 2025).

The honest gap: Leucent's figures were invented, because the bar didn't exist, and the site said "Waitlist open". That was fine for a disclosed experiment. With a real product you don't need it, and the method works better.

## Licence

Code and scripts: [MIT](LICENSE). Guide, templates and example data: [CC BY 4.0](LICENSE-CONTENT.md). Use them, adapt them, credit the source.

Made by [Luke Taplin](https://www.linkedin.com/in/luketaplin/). If you try it, I'd love to hear how it goes.
