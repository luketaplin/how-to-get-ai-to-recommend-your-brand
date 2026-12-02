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

## Apps
- **Store listings are sources.** Keep the App Store and Google Play descriptions current and consistent with the site; assistants quote them.
- **One page per job the app does**, answering "free app for X" style questions directly.

## Professional services
- **Specific beats general.** "Employment lawyer for startups in Manchester" over "law firm".
- **Credentials as facts:** memberships, accreditations, sectors, fixed prices, each verifiable.

## Every business: search your own name first
Before planning anything, ask each assistant "What is [brand]?" and "What is [brand] [category]?". Two of our test runs found other companies with the same name. If that happens, see the name-clash section of `fix-wrong-facts.md`.
