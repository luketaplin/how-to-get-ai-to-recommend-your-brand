# 3a. Put your data where AI already looks

**The point:** publish a sourced dataset on sites crawlers visit every day. This is what got Leucent into ChatGPT.

**You'll end with:** one CSV and README, published on GitHub, GitHub Pages and Hugging Face, all identical, all linking back. Templates: `templates/dataset.csv`, `templates/dataset-README.md`. Script: `scripts/build_dataset_page.py`.

## What it is
A clean, useful table of facts about the whole category (not just the brand), with a source for every figure, published on hosts AI tools already trust.

## Why it matters
New domains are slow to get crawled and slow to be trusted. GitHub and Hugging Face aren't. A neutral-looking, well-sourced dataset is exactly the kind of page an assistant likes to cite, and it carries your figures alongside everyone else's.

## Small categories
If only two to four products really compete, a dataset of them looks thin and reads like an ad. Widen it to what the buyer is actually choosing between: the direct rivals plus the alternatives (for an office drinks dispenser: bottled water, vending machines, standard coolers), compared on the facts buyers ask about. Or publish a buyer's checklist with sourced figures for each option.

## The CSV
One row per product. Columns that matter:
- `product`, `brand`
- the key figure as `<figure>_min` and `<figure>_max` (a range when sources disagree or flavours differ)
- `basis`: where the figure came from: "Stated on label", "Stated by brand", "Estimate", "Brand estimate, not verified"
- other facts buyers compare on
- `source_url` for every row
- `notes` for anything a reader should know ("We make this product")

Research competitor figures from labels, brand pages and retailer listings. Where you estimate, say so and say how. Never fill a gap with a guess presented as fact.

## The README
It becomes the page people and crawlers read first, so treat it like a question page:
1. **Line one answers the question** the dataset is about.
2. **Who made this:** "Compiled by [brand], which makes one of the products listed, so we aren't neutral."
3. **A short table** of the top products and figures.
4. **By question:** links to each question page.
5. **Columns:** what each one means.
6. **Sources and method:** how estimates were made. **Licence:** CC BY 4.0 is a good default.

## How to publish
1. **GitHub:** create a public repo named with the words people search ("leucine-in-protein-bars"). Add the CSV and README.
2. **GitHub Pages:** run `python3 scripts/build_dataset_page.py data.csv site/ --title "..." --site https://yourbrand.com --repo https://github.com/you/repo`, commit the output, and turn on Pages (Settings > Pages). This gives a sortable HTML table with Dataset and FAQ markup.
3. **Hugging Face:** create a dataset (huggingface.co/new-dataset), upload the same CSV, and paste the README as the dataset card.
4. **Cross-link:** site links to all three; each copy links to the site and the others. Add the URLs to the Dataset markup's `sameAs` and to llms.txt.
5. **Keep them identical.** When a figure changes, change all copies the same day.

The user has to do the publishing from their own accounts. Prepare every file and give exact steps.

## How we did it
A 16-bar dataset: leucine and protein per bar, collagen, added leucine, and the basis and source for each figure. Same CSV on our site, GitHub, GitHub Pages and Hugging Face. The README said up front that we make one of the bars, so we aren't neutral.

Within ten days the GitHub copy ranked third on Bing for "which protein bar has the most leucine", while our own comparison page still wasn't crawled. On 20 November ChatGPT named Leucent for the first time, in both runs of "How much leucine is in a Quest bar, and is there a bar with more?". Its source was the GitHub dataset, not our website. It even reused our wording for a competitor's figure ("unverified brand estimate"). ChatGPT drew on the dataset in answers to 4 of our 15 questions.

## Watch out
Being the source isn't being the pick. Three of those four answers used our data to recommend other bars and left us out. The dataset helps competitors too, and that's part of why it's trusted.
