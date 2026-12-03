# Consistency audit: make your own site agree with itself

**Use this when:** the brand is established and has a site of more than a handful of pages, especially one built up over years, across agencies, or in several languages. Run it before 1a: an assistant that reads three different figures for the same fact will repeat whichever it saw last, or none of them.

**You'll end with:** a filled-in `templates/facts-sheet.md` with every conflict marked, and a short fix list (`site-audit.md`) a web agency can work from.

## Why it matters
Assistants don't weigh which of your pages is the "real" one. They quote what they read. If the homepage says 10 flavours, the product page says eight and the llms.txt says six, a buyer can get any of those back. Competitors' comparison pages then copy whichever version suits them.

## How to do it
1. **Run the checker on the important pages in one go:** `check_site.py https://brand.com --page /pricing --page /product --page /about`. Note rating markup, a price of 0, Lorem ipsum, placeholder text and llms.txt links that point to old domains.
2. **Read the pages a buyer would:** homepage, product, pricing, comparison pages, about, FAQ, and the main language versions. Also read the structured data and the llms.txt, because assistants read those even though visitors don't.
3. **Fill in the facts sheet as you read.** For every fact (counts, prices, scores, dates, markets, models, claims), record the value and the URL. When two pages disagree, mark the row **CONFLICT** and list each version with its URL.
4. **Look for the usual suspects:**
   - Figures that drifted as the product changed (flavour counts, prices, plan names).
   - Scores and ratings with no source or method (a "4.5/5" on one page, "4.8/5" on another).
   - Structured data that says something the page doesn't: ratings, review counts, prices, availability.
   - llms.txt or sitemap links on an old domain or a retired subdomain.
   - Template or placeholder text left in the page code (Lorem ipsum, [Company name]).
   - Pages in one language with titles or descriptions in another.
   - Comparison pages about competitors that are out of date.
   - Social handles or profile links that differ between pages.
5. **Check what others say about you.** Search "[brand] vs" and "[brand] review". If a competitor or comparison site publishes figures about you, note them and whether they're right (see `fix-wrong-facts.md`).
6. **Write the fix list,** most important first: anything an assistant could repeat as a wrong fact (prices, ratings, counts), then broken or old links, then housekeeping. For each item: the page, what's wrong, what it should say, and who decides (some conflicts need the user to pick the true answer).
7. **Ask the user to settle every CONFLICT** before writing new pages or datasets. Don't pick one yourself.

## Watch out
- Don't fix conflicts by guessing the newest figure. Ask.
- A rating in structured data needs real reviews shown on the page. A service satisfaction score is not a product review count.
- After the fixes go live, request a recrawl (2c), because assistants answer from the version the search engine last saw.
