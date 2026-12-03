# Adapting the method to different businesses

The steps were proven on a consumer product with one standout number. Most businesses aren't that. Read this before 1a when the user is a local business, a service, B2B software or an app, then use the steps with these swaps.

| | Consumer product | Local business | B2B software | App | Professional service |
|---|---|---|---|---|---|
| **"The number" (1a)** | A spec, dose or size | Response time, area covered, hours, price for a common job | Setup time, price per seat, integrations, company size it suits | Price, a feature competitors lack, platform | Specialism, turnaround, fixed price, sector |
| **Questions to win** | "Which X has the most Y?" | "Emergency plumber in [area] tonight", "[trade] in [suburb] open Sunday" | "[Category] for [company size or sector]", "[Competitor] alternative for [need]", "Does [competitor] do [thing]?" | "Free app for [job]", "[Competitor] alternative without [annoyance]" | "[Service] for [sector] in [place]" |
| **Trusted hosts (3a)** | GitHub/Hugging Face dataset | Bing Places, Google Business Profile, Apple Business Connect, Yelp, trade directories | G2, Capterra, TrustRadius, integration marketplaces, GitHub (if technical) | App Store and Google Play listings, comparison sites | Professional bodies, directories, sector publications |
| **"Buy" page (4b)** | Product page with price and stock | Booking or call page with hours and area | Pricing and demo pages | Store listing | Contact or booking page with prices where possible |
| **Structured data** | Product, Offer | LocalBusiness or the specific type (Plumber, Dentist...), areaServed, openingHours | SoftwareApplication, Organization, FAQPage | MobileApplication / SoftwareApplication | ProfessionalService, Organization |

## Local businesses
- **Listings are the biggest lever.** ChatGPT's local answers draw heavily on Bing's local data and on directories. Claim and complete Bing Places, Google Business Profile and Apple Business Connect, and check Yelp and the main trade directories in your country.
- **Identical details everywhere:** name, address (or service area), phone, hours. Mismatches confuse assistants.
- **Honest reviews:** ask every recent customer, not only happy ones, through the platform's own tools. No incentives tied to positive ratings, no gating. Reply to reviews.
- **One strong page per service and area you really cover.** No copy-paste suburb pages with the town name swapped: search engines treat them as spam, and they add nothing an assistant can quote.
- **Ask from the right place.** Local answers depend on where the asker is. Run baseline questions with the location in the question ("in Leeds"), and note where you were when you asked.
- **Directories that already rank** (Checkatrade, Yell, TrustATrader in the UK): being listed is a business decision with costs; weigh it, don't treat it as required.

## B2B software
- **Don't chase "best [category] software".** That's a control question. Aim at narrower ones: company size, sector, a use case, "[competitor] alternative for X", "does [competitor] do X?".
- **Review platforms matter most.** G2 and Capterra pages are cited constantly for software questions. Ask real customers for reviews through the platforms' own invite tools.
- **Integration marketplaces** (the app directories of the tools you connect to) put your name next to bigger brands on trusted sites.
- **Comparison pages** against named competitors, with a sourced, dated feature and price table and a "we're not neutral" note. Competitor prices change often: add a `checked_on` date and recheck monthly.
- **The dataset (3a)** can be a public comparison of tools in your niche, or a benchmark you can genuinely publish.

## B2B rental or subscription hardware
A device placed with the customer, plus refills, service or a monthly fee: office drink dispensers, coffee machines, printers, water coolers, EV chargers.
- **"The number":** what the buyer pays and gets per month or per use, the footprint (fits a 60 cm cabinet), upkeep time, how many people it suits, service response time. Publish at least a price range if you can; "ask for a quote" gives assistants nothing to repeat.
- **Questions to win:** "[Competitor] alternative for [office size or sector] in [country]", "healthy alternative to [the thing you replace] for our office", "what does [competitor] cost per [unit], and is there one where you only pay for what you use?".
- **Trusted sites:** sector and facilities-management directories, procurement marketplaces, award listings, customer case studies on customers' own sites, LinkedIn.
- **The dataset (3a):** the category is often small (two to four direct rivals). Widen it to what the buyer is really choosing between: your device, direct rivals, and the alternatives you replace (bottled water, vending machines, coolers), compared on the facts buyers ask about.
- **Structured data:** Product with Offer (only real prices), Service, Organization.
- **Watch out:** health and "functional" claims on drinks or food fall under food-law rules (see 1c).

## Apps
- **Store listings are sources.** Keep the App Store and Google Play descriptions current and consistent with the site; assistants quote them.
- **One page per job the app does**, answering "free app for X" style questions directly.

## Professional services
- **Specific beats general.** "Employment lawyer for startups in Manchester" over "law firm".
- **Credentials as facts:** memberships, accreditations, sectors, fixed prices, each verifiable.

## Every business: search your own name first
Before planning anything, ask each assistant "What is [brand]?" and "What is [brand] [category]?". Two of our test runs found other companies with the same name. If that happens, see the name-clash section of `fix-wrong-facts.md`.

## Selling in more than one language
- **One set of facts, every language.** Fill the facts sheet once, then translate. Counts, prices and scores must match across language versions; a figure updated in Dutch but not English is a conflict (see `consistency-audit.md`).
- **Titles and descriptions in the page's language.** An English page with a Dutch title confuses both searchers and assistants.
- **hreflang tags** link the language versions of each page so search engines show the right one.
- **Ask in each language.** Run your question set in each main language, from each country, because assistants answer from different sources.
- **llms.txt:** point to the language versions explicitly, and keep links on your current domain.
