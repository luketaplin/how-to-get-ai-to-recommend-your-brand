# 2a. Build a page for every question

**The point:** one page per question, with the answer in its first two sentences.

**You'll end with:** a page per long-tail question. Template: `templates/page-template.html`.

## What it is
A page whose title and main heading are the question, whose opening lines answer it directly, with a sourced comparison table and a short FAQ underneath.

## Why it matters
Assistants lift short, direct answers and clear numbers. A page that matches the question word for word is far easier to pick as a source than a general product page or a blog post that warms up for three paragraphs.

## Anatomy, top to bottom
1. **Title and H1 are the question** (or very close): "Best protein bar for lifters over 50".
2. **Short answer first.** Two sentences that name products and give numbers. Example from our over-50 page: "If you're over 50, choose a protein bar with about 3 g of leucine and at least 20 g of complete protein. Our top pick for lifters over 50 is Leucent 3.0 ... EVOBAR and Pursuit also reach both."
3. **Comparison table with sources.** Real figures for competitors, a source link for each, and a note on whether each figure came from a label, the brand, or your own estimate.
4. **Bias note.** If you list yourself first: "We make [brand], so we're not neutral."
5. **FAQ.** Three to six follow-up questions with two-to-three-sentence answers, plus FAQPage structured data that matches them word for word.
6. **Links.** Every question page links to the others, the product page and the dataset (3a).

## How to do it
1. Take each long-tail question from 1b and give it its own URL with the question's words in it (`/protein-bar-for-over-50`).
2. Write the short answer first, then everything else.
3. Build the table from the dataset (3a) so figures stay identical everywhere.
4. Keep every word in real HTML text. No text baked into images, video or canvas, and no content that only appears after a click or script runs.
5. Make it fast and calm. Design can be ambitious on the homepage; question pages should be text-first.
6. Add the page to the sitemap and llms.txt (2b), then ping IndexNow and request indexing (2c).

## How we did it
Our homepage was a scroll story with a WebGL particle field, but every word was still in the HTML underneath. Inner pages were calm and text-first. We ended with 11 pages, most named after a question: Quest bars, lifters over 50, bars without collagen, cutting, muscle protein synthesis.

## Watch out
The page that won us ChatGPT (the Quest question) was only added two weeks in, after we read ChatGPT's answers to that question. Read the current answers first, then write a better one.
