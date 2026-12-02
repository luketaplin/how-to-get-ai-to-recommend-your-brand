"""Builds guide.html for 'How to get AI to recommend your brand'.

Render modes (URL query):
  guide.html?mode=bg&page=N   only page N, text hidden (bakes background JPEGs)
  guide.html?mode=live&page=N live effects, one page (for checking)
  guide.html                  baked backgrounds + vector text (printed to PDF)
Run: python3 build.py && ./render.sh
"""
from pathlib import Path

HERE = Path(__file__).parent
LINKEDIN = "https://www.linkedin.com/in/luketaplin/"
TITLE = "How to get AI to recommend your brand"
pages = []


def add(theme, body, bg):
    pages.append((theme, body, bg))


def glow(x, y, size, op=0.8):
    return f'<div class="glow" style="width:{size}px;height:{size}px;left:{x}px;top:{y}px;opacity:{op}"></div>'


def film(x, y, w, h, rot):
    return f'<div class="film" style="width:{w}px;height:{h}px;left:{x}px;top:{y}px;transform:rotate({rot}deg)"></div>'


def slab(x, y, w, h, inner, pad=40):
    return (f'<div class="slab" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="slab-in"><div class="frost"></div><div class="tint"></div><div class="sheen"></div>'
            f'<div class="slab-content" style="padding:{pad}px">{inner}</div></div></div>')


def rows(items, cls=""):
    out = "".join(f'<div><span class="k">{a}</span><span>{b}</span></div>' for a, b in items)
    return f'<div class="rows {cls}">{out}</div>'


BGS = [film(-120, 60, 800, 280, -20) + glow(110, 230, 400),
       film(-80, 420, 760, 260, 14) + glow(140, 120, 380),
       film(-160, 260, 820, 300, -8) + glow(60, 420, 420, .75)]


def side_slab(code, title, summary, meta):
    """Left tile: where the eye lands first. Code, title, one-line point, then the practical bits."""
    m = "".join(f'<div><span class="mk">{k}</span><span class="mv">{v}</span></div>' for k, v in meta)
    return slab(48, 48, 440, 804,
                f'<div class="code">{code}</div>'
                f'<div class="h2 st">{title}</div>'
                f'<p class="lede">{summary}</p>'
                f'<div class="meta">{m}</div>', pad=36)


def step(code, title, summary, meta, what, why, how, eg, eg_visual, watch, bgv=0):
    hows = "".join(f'<li><span class="hn">{i+1}</span><span>{h}</span></li>' for i, h in enumerate(how))
    body = (side_slab(code, title, summary, meta) +
            '<div class="main">'
            f'<div class="top"><div><h3>What it is</h3><p class="body">{what}</p></div>'
            f'<div><h3>Why it matters</h3><p class="body">{why}</p></div></div>'
            f'<div class="how"><h3>How to do it</h3><ol>{hows}</ol></div>'
            f'<div class="eg"><div class="eg-text"><h3>How we did it</h3><p class="body">{eg}</p>'
            f'<p class="body watch"><b>Watch out.</b> {watch}</p></div>'
            f'<div class="eg-vis">{eg_visual}</div></div>'
            '</div>')
    add("light", body, BGS[bgv % 3])


def detail(code, title, summary, meta, cols, bgv=0):
    inner = "".join(f'<div class="dcol">{c}</div>' for c in cols)
    body = side_slab(code, title, summary, meta) + f'<div class="dmain n{len(cols)}">{inner}</div>'
    add("light", body, BGS[bgv % 3])


def filecard(name, where, what, why, how, snippet):
    return (f'<h3 class="fname">{name}</h3><p class="where">{where}</p>'
            f'<p class="body"><b>What.</b> {what}</p>'
            f'<p class="body"><b>Why.</b> {why}</p>'
            f'<p class="body"><b>How.</b> {how}</p>'
            f'<pre class="snip">{snippet}</pre>')


def opener(num, name, line, items, bg):
    lst = "".join(f'<div><span class="n">{n}</span><span class="t">{t}</span></div>' for n, t in items)
    body = (slab(64, 64, 640, 772,
                 f'<div class="display" style="font-size:340px;margin-left:-14px">{num}</div>'
                 f'<div style="position:absolute;left:44px;right:44px;bottom:44px"><div class="h1" style="font-size:96px">{name}</div>'
                 f'<p class="body" style="margin-top:18px;font-size:22px">{line}</p></div>', pad=44)
            + f'<div class="opener-list"><div class="olist">{lst}</div></div>')
    add("dark", body, bg)


def bars(items):
    return '<div class="bars">' + "".join(
        f'<div class="bar"><div class="fill{" hot" if hot else ""}" style="width:{w}%"></div><span>{t}</span></div>' for t, w, hot in items) + '</div>'


def stat(n, label):
    return f'<div class="stat">{n}</div><p class="statl">{label}</p>'


E = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# =============================================================== cover
add("dark",
    slab(400, 110, 800, 680,
         f'<div class="h1" style="font-size:84px">{TITLE}</div>'
         '<p class="body" style="position:absolute;left:44px;right:44px;bottom:40px;font-size:22px;color:var(--ink)">'
         'A step-by-step guide from a six-week experiment, where ChatGPT, Gemini, Bing and Google\'s AI Overview all named a protein bar that didn\'t exist.</p>', pad=44)
    + '<p class="small" style="position:absolute;left:64px;bottom:56px">November 2026</p>',
    film(280, 190, 1100, 420, -15) + glow(560, 250, 380, .9))

# =============================================================== contents
toc = [("1", "Plan", [("1a", "Find a question you can win"), ("1b", "Write your questions and take a baseline"), ("1c", "Set your rules")]),
       ("2", "Build", [("2a", "Build a page for every question"), ("2b", "Make it easy for machines to read"), ("2c", "Get indexed by Google and Bing")]),
       ("3", "Spread", [("3a", "Put your data where AI already looks"), ("3b", "Get mentioned beyond your own site"), ("3c", "Match the exact words people use")]),
       ("4", "Measure", [("4a", "Measure every week"), ("4b", "Make it real")])]
toc_html = "".join(
    f'<div class="tpart"><div class="tnum">{n}</div><div class="tname">{name}</div>'
    + "".join(f'<div class="titem"><span>{c}</span>{t}</div>' for c, t in items) + '</div>' for n, name, items in toc)
add("light",
    slab(48, 48, 440, 804,
         '<div class="h1" style="font-size:72px">Contents</div>'
         '<div style="position:absolute;left:36px;right:36px;bottom:36px">'
         + rows([("Before you start", ""), ("The wins", ""), ("Six weeks, in numbers", ""), ("How AI picks what to recommend", "")], "tight")
         + '<div style="height:18px"></div>'
         + rows([("What we learned", ""), ("The honest bits", ""), ("Your six-week checklist", "")], "tight") + '</div>', pad=36)
    + f'<div class="toc">{toc_html}</div>',
    BGS[1])

# =============================================================== before you start
add("light",
    slab(48, 48, 440, 804,
         '<div class="h1" style="font-size:64px">Before you start</div>'
         '<p class="lede" style="position:absolute;left:36px;right:36px;bottom:36px">'
         'In October 2026 I made up a protein bar called Leucent 3.0. It had a website, a dataset and a few posts. '
         'It had no product, no ad budget and no reviews.</p>', pad=36)
    + '<div style="position:absolute;left:560px;top:64px;width:900px">'
      '<div class="h2" style="font-size:46px;max-width:860px">The question: could I get ChatGPT to recommend a brand that doesn\'t exist?</div>'
      '<p class="body" style="margin-top:30px;max-width:820px;font-size:20px">Six weeks later, ChatGPT, Bing\'s AI, Google\'s AI Overview and Gemini had all named it. '
      'Bing\'s AI called it one of "the highest-leucine protein bars currently available".</p>'
      '<p class="body" style="margin-top:18px;max-width:820px;font-size:20px">This guide is the method, written up so you can use it on a real product. '
      'Everything Leucent did works better when the figures are true and there\'s something to buy. Where we pushed our luck, I\'ve said so.</p>'
      + rows([("Who it's for", "Small brands, marketers and agencies who want to come up when people ask an AI what to buy"),
              ("What you need", "A website you control, a few hours a week for six weeks, and one honest number that sets you apart"),
              ("What it doesn't need", "Ad spend, link buying or fake reviews. We used none of them"),
              ("How to read it", "Four parts, each with lettered steps. Every step says what to do, why it matters and how to do it, then shows how we did it")], "wide")
      + '</div>',
    film(-120, 420, 820, 280, 12) + glow(150, 120, 380))

# =============================================================== the wins
wins = [("<b>ChatGPT</b> named Leucent 3.0 in both runs", "Asked \"How much leucine is in a Quest bar, and is there a bar with more?\" Its source was our GitHub dataset.", "20 Nov"),
        ("<b>ChatGPT</b> used our data in 4 of 15 answers", "It also found the brand by name for the first time, after five weeks of drawing a blank.", "20 Nov"),
        ("<b>Bing AI</b> called it \"currently available\"", "Ranked Leucent 2nd for \"top high leucine protein bars\" and gave the brand its own Key Facts summary.", "13 and 20 Nov"),
        ("<b>Copilot</b> cited our site 15 times", "Counted in Bing Webmaster Tools' AI performance report, across Copilot and partner answers.", "by 10 Nov"),
        ("<b>Google's AI Overview</b> listed Leucent first", "For \"highest leucine protein bars\", above bars you can actually buy.", "1 Nov"),
        ("<b>Gemini</b> put it top of its table", "For \"highest leucine protein bars\", including on a brand-new account with no history.", "1 Nov")]
win_html = "".join(f'<div class="win"><div class="wh">{h}</div><p class="wb">{b} <span>{d}</span></p></div>' for h, b, d in wins)
add("dark",
    slab(48, 48, 440, 804,
         '<div class="h1" style="font-size:80px">The wins</div>'
         '<p class="lede">No product, no ad spend, no reviews. In six weeks, every major AI answer engine we tested named Leucent at least once.</p>'
         '<div class="meta">' + "".join(f'<div><span class="mk">{k}</span><span class="mv">{v}</span></div>' for k, v in
                                        [("Ad spend", "£0"), ("Reviews", "0"), ("Bought links", "0"), ("Bars sold", "0")]) + '</div>', pad=36)
    + f'<div class="wins">{win_html}</div>',
    film(-100, 100, 800, 280, -16) + glow(140, 380, 420, .85) + glow(1100, 520, 360, .45))

# =============================================================== numbers
add("dark",
    '<div class="h1" style="position:absolute;left:64px;top:56px;font-size:80px">Six weeks,<br>in numbers</div>'
    '<div class="bigstats">'
    '<div><div class="stat xl">#1</div><p class="statl">on Bing for "which protein bar has the most leucine"</p></div>'
    '<div><div class="stat xl">4<span>/7</span></div><p class="statl">of Bing\'s top results for that question were ours (14 Nov)</p></div>'
    '<div><div class="stat xl">354</div><p class="statl">Google search impressions in 28 days</p></div>'
    '<div><div class="stat xl">2<span>/30</span></div><p class="statl">ChatGPT runs naming us, up from zero</p></div></div>'
    + slab(48, 420, 1420, 330,
           '<table class="tbl"><tr class="hd"><td>Check</td><td>ChatGPT</td><td>Bing AI</td><td>Google AI Overview / Gemini</td><td>Waitlist signups</td></tr>'
           '<tr><td>Baseline, 15 Oct</td><td>0 of 15</td><td>No</td><td>No</td><td>0</td></tr>'
           '<tr><td>Week 1, 25 Oct</td><td>0 of 15</td><td>No</td><td>No</td><td>0</td></tr>'
           '<tr><td>Week 2, 1 Nov</td><td>0 of 15</td><td>No</td><td>Yes</td><td>0</td></tr>'
           '<tr class="winrow"><td><span class="dot"></span>Week 5, 20 Nov</td><td><b>1 of 15</b></td><td><b>Yes</b></td><td>Dropped 13 Nov</td><td>1</td></tr></table>', pad=30)
    + '<p class="small" style="position:absolute;left:64px;bottom:52px;width:1000px">Our target was 2 of 8 niche questions in ChatGPT. We got 1. '
      'Google and Gemini dropped us on 13 Nov after recrawling an older version of our page (see 4a).</p>',
    glow(980, 380, 420, .75) + film(760, 420, 800, 260, -12))

# =============================================================== how AI picks
chain = [("Your page gets into a search index.", "ChatGPT and Copilot lean heavily on Bing. Gemini and AI Overviews use Google.", "2b, 2c"),
         ("It's picked as a source for the question.", "Pages that match the exact question, on sites the engine already trusts, get picked first.", "2a, 3a, 3c"),
         ("The answer is easy to lift.", "A clear number, a short direct answer and a table are easy to quote.", "1a, 2a"),
         ("The assistant trusts it enough to name you.", "Ideally because more than one source says the same thing.", "3a, 3b")]
chain_html = "".join(f'<div class="chain"><span class="cn">{i+1}</span><p class="body"><b>{a}</b> {b}</p><span class="fix">{f}</span></div>' for i, (a, b, f) in enumerate(chain))
add("light",
    slab(48, 48, 440, 804,
         '<div class="h1" style="font-size:62px">How AI picks what to recommend</div>'
         '<p class="lede" style="position:absolute;left:36px;right:36px;bottom:36px">When you ask ChatGPT, Copilot or Gemini "which X should I buy?", '
         'it usually runs a web search behind the scenes, reads a handful of pages and writes its answer from them.</p>', pad=36)
    + f'<div style="position:absolute;left:560px;top:64px;width:900px"><div class="chainhd"><span></span><span>The chain</span><span>Steps that help</span></div>{chain_html}'
      '<p class="body" style="margin-top:30px;font-size:20px">Every step in this guide strengthens one link in that chain. Miss a link and the rest can\'t help.</p></div>',
    film(-100, 80, 760, 260, -18) + glow(160, 300, 400))

# =============================================================== PART 1
opener("1", "Plan", "Decide what you're trying to win, how you'll measure it, and where your lines are.",
       [("1a", "Find a question you can win"), ("1b", "Write your questions and take a baseline"), ("1c", "Set your rules")],
       film(-100, 120, 880, 300, -18) + glow(160, 340, 420, .85))

step("1a", "Find a question you can win",
     "Pick a narrow question where your product has a real number nobody else is shouting about.",
     [("You'll need", "An hour with ChatGPT, Gemini and Copilot"), ("You'll end with", "Your angle in one line, and a shortlist of questions")],
     "A specific question real buyers ask an AI assistant, narrow enough that today's answers are weak, where your product has a fact that answers it.",
     "Big questions like \"best running shoes\" are owned by big brands, retailers and review sites. You won't move them. Narrow questions have thinner answers, fewer sources, and room for a new one.",
     ["List the questions customers ask before they buy. Sales calls, reviews, Reddit threads and Google's \"People also ask\" are good sources.",
      "Ask each one in ChatGPT, Gemini and Copilot. Note who gets named and which sites get cited.",
      "Keep the questions where answers are vague, out of date or name nobody in particular.",
      "Find your number: one honest, specific fact that answers the question better than anyone.",
      "Write your angle: <i>[Product] is the [category] with [fact], for [person].</i>"],
     "Protein bars are crowded, so we picked a side door. Labels sell protein by the gram, but leucine is the amino acid that switches on muscle building, and research points to about 2.5 to 3 g per meal. Our angle: \"Leucent 3.0 is the protein bar with 3 g of leucine, for lifters who count the right thing.\" The number went in the name, the logo and every headline.",
     bars([("Most bars: 1.5 to 2.2 g leucine", 62, False), ("Leucent 3.0: 3 g", 85, True)]),
     "We thought 3 g was close to unique. At least four other bars claimed about 3 g or more. Check the competition properly before you build.",
     bgv=0)

step("1b", "Write your questions and take a baseline",
     "Fix the exact questions you want to win, then check every one before you change anything.",
     [("You'll need", "A spreadsheet and a logged-out browser"), ("You'll end with", "A question set and a baseline log"), ("Template", "questions.csv, tracking-log.csv")],
     "A fixed list of 10 to 15 questions, worded the way people really type, that you'll ask the same way every week.",
     "AI answers change from run to run and day to day. Without fixed wording and a starting point, you can't tell a real win from noise.",
     ["Write about 8 long-tail questions you expect to win, 3 broader ones you might, and 4 big controls you won't.",
      "Use a buyer's words, even the chatty ones: \"I'm 58 and lift weights. Which bar is best at my age?\"",
      "Ask each in a logged-out or temporary chat with web search on. Type it in.",
      "Ask each question twice. Log the date, assistant, whether you were named, your position and the other brands.",
      "Set a target, such as being named in 2 of your 8 long-tail questions within six weeks."],
     "15 questions, asked twice each on launch day. Result: 0 of 15. Two from the list: \"How much leucine is in a Quest bar, and is there a bar with more?\" (long-tail, and our eventual first win) and \"What's the best protein bar?\" (a control we never expected to win).",
     stat("0 of 15", "questions named Leucent at baseline, 15 Oct"),
     "Our first checks pre-filled the question through a link instead of typing it, which may have changed results. Pick one method and stick to it.",
     bgv=1)

step("1c", "Set your rules",
     "Decide where your lines are before results tempt you over them.",
     [("You'll need", "Ten minutes"), ("You'll end with", "One page of rules everyone on the project follows")],
     "A short written list of what you will and won't do to get recommended.",
     "AI answers are easy to game in the short term, and it gets tempting once you're close. Fake reviews and undisclosed posts get you banned from communities, flagged by platforms and caught out by customers.",
     ["Write your must-nots: no fake reviews, invented figures, bought links or hidden text for AI.",
      "Write your disclosures: say you're not neutral on any comparison that puts you first.",
      "Say who you are whenever you post in a community.",
      "Write what's fair game: leading your own tables, picking comparisons that suit you, matching exact questions.",
      "Share it with anyone else who touches the project."],
     "No paid media, no fake reviews, no bought links. We added \"no outright lies\" once we were in it. Being cheeky was allowed: Leucent led our own tables, but every one said \"we're not neutral\" and competitor figures stayed real.",
     rows([("Fair game", "Leading your own tables"), ("", "Pages that match the question"), ("Off-limits", "Fake reviews or comments"), ("", "Invented studies or numbers"), ("", "Undisclosed community posts")], "dk"),
     "Every Reddit post we tried was removed, even with a bias disclosure. Don't make new accounts to get around it.",
     bgv=2)

# =============================================================== PART 2
opener("2", "Build", "Pages that answer the questions, files machines can read, and search engines that know you exist.",
       [("2a", "Build a page for every question"), ("2b", "Make it easy for machines to read"), ("2c", "Get indexed by Google and Bing")],
       film(-60, 420, 860, 300, 14) + glow(200, 120, 420, .85))

step("2a", "Build a page for every question",
     "One page per question, with the answer in its first two sentences.",
     [("You'll need", "Access to your site or CMS"), ("You'll end with", "A page for each long-tail question"), ("Template", "page-template.html")],
     "A page whose heading is the question and whose opening lines answer it directly, with a comparison table and a short FAQ underneath.",
     "Assistants lift short, direct answers and clear numbers. A page that matches the question word for word is far easier to pick as a source than a general product page.",
     ["Use the question, or close to it, as the page title and main heading.",
      "Answer in the first two sentences: name the products and give the numbers.",
      "Add a comparison table with real figures and a source for each competitor.",
      "If you put yourself first, say you're not neutral.",
      "End with a short FAQ covering the follow-up questions.",
      "Keep every word in real HTML text, and link each question page to the others."],
     "Our homepage was a scroll story with a WebGL particle field, but every word was still in the HTML underneath. The inner pages were calm and text-first. By the end we had 11, most named after a question: Quest bars, lifters over 50, bars without collagen, cutting.",
     stat("11 pages", "most of them named after a question"),
     "The page that won us ChatGPT, the Quest question, was only added two weeks in, after we read ChatGPT's answers. Read the answers first, then write a better one.",
     bgv=0)

anat = ('<div class="wire">'
        '<div class="wbar"><i></i><i></i><i></i><span>yourbrand.com/protein-bar-for-over-50</span></div>'
        '<div class="wpad"><div class="wh1"><b>1</b>Best protein bar for lifters over 50</div>'
        '<div class="wans"><b>2</b>If you\'re over 50, choose a protein bar with about 3 g of leucine and at least 20 g of complete protein. Our top pick is Leucent 3.0 &hellip; EVOBAR and Pursuit also reach both.</div>'
        '<div class="wtbl"><b>3</b><div><span>Bar</span><span>Leucine</span><span>Protein</span><span>Source</span></div><div><span>Leucent 3.0</span><span>3.0 g</span><span>21 g</span><span>us</span></div><div><span>EVOBAR</span><span>3.0 to 3.3 g</span><span>20 to 23 g</span><span>brand</span></div><div><span>Quest</span><span>1.9 to 2.2 g</span><span>21 g</span><span>estimate</span></div></div>'
        '<div class="wnote"><b>4</b>We make Leucent, so we\'re not neutral.</div>'
        '<div class="wfaq"><b>5</b>FAQ &nbsp;·&nbsp; How much leucine do over-50s need? &nbsp;·&nbsp; Is whey better than collagen?</div>'
        '<div class="wlinks"><b>6</b><span>Quest bar leucine</span><span>No-collagen bars</span><span>Compare all 16</span></div>'
        '</div></div>')
callouts = rows([("1  Title is the question", "Matches the words people type"),
                 ("2  Short answer first", "Products and numbers in two sentences"),
                 ("3  Table with sources", "Real figures, and where each came from"),
                 ("4  Bias note", "Say so if you put yourself first"),
                 ("5  FAQ", "Follow-up questions, with FAQPage markup"),
                 ("6  Links", "Every question page links to the others")], "callouts")
detail("2a", "Anatomy of a question page",
       "Six parts, top to bottom. The example is our over-50 page, simplified.",
       [("Short answer", "Two sentences, products and numbers"), ("Keep it", "Calm and fast, every word in HTML"), ("Template", "page-template.html")],
       [anat, '<h3>What each part does</h3>' + callouts +
        '<p class="body" style="margin-top:20px">Figures are from our dataset. The real page shows a source for every figure and whether it came from a label, the brand or our estimate.</p>'],
       bgv=1)

step("2b", "Make it easy for machines to read",
     "A handful of small files tell crawlers and AI tools who you are, what's on your site and what they may read.",
     [("You'll need", "Access to your site's root folder or CMS settings"), ("You'll end with", "Five files and tags in place"), ("Templates", "robots.txt, sitemap.xml, llms.txt")],
     "Plain files and tags that sit alongside your pages: robots.txt, sitemap.xml, llms.txt, structured data, canonical tags and meta descriptions. Visitors never see them. Crawlers read them first.",
     "They decide whether AI crawlers are allowed in, how fast new pages get found, and whether your facts can be read without guesswork. They're an afternoon's work and they help every other step.",
     ["Check yourbrand.com/robots.txt. Make sure it doesn't block AI crawlers, then name them and allow them.",
      "Make sure you have a sitemap.xml listing every page with honest dates. Most CMSs make one for you.",
      "Write an llms.txt: one paragraph about you and your number, then a line per page.",
      "Add structured data (JSON-LD) for your product, your FAQs and any dataset.",
      "Set a canonical tag on every page and keep meta descriptions short, with your number in them."],
     "All of it from day one. Our llms.txt opened with one paragraph about the bar, its 3 g figure and the full nutrition panel, then a line per page. Bing flagged our meta descriptions for running over 155 characters, so we cut all seven.",
     '<pre class="snip dk">&gt; Leucent makes Leucent 3.0, a high-leucine protein bar with 3.0 g of leucine per 55 g bar &hellip; Waitlist open.\n\n## Pages\n- High-leucine protein bars: leucine per bar for 16 bars</pre>',
     "Structured data has to match what's visible on the page. We had to rebuild the FAQ markup on five pages after it drifted. Never add review markup you haven't earned.",
     bgv=2)

detail("2b", "The files, part 1",
       "Robots and sitemaps: who's allowed in, and where everything is.",
       [("Lives at", "yourbrand.com/robots.txt and /sitemap.xml"), ("Check", "Open both in a browser. If they load, crawlers can read them")],
       [filecard("robots.txt", "yourbrand.com/robots.txt",
                 "A plain-text file that tells crawlers which parts of your site they may read.",
                 "Some sites block AI crawlers by accident, through a plugin, a CDN setting or an old rule. If OpenAI's search crawler can't read you, ChatGPT search can't cite you.",
                 "Create a text file called robots.txt in your site's root. Allow everyone, then name the AI and search crawlers you want, and point to your sitemap.",
                 "User-agent: *\nAllow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n\nUser-agent: Bingbot\nAllow: /\n\nSitemap: https://yourbrand.com/sitemap.xml"),
        filecard("sitemap.xml", "yourbrand.com/sitemap.xml",
                 "A list of every page on your site, with the date each one last changed.",
                 "New sites have few links pointing at them, so crawlers find pages slowly. A sitemap hands them the full list, and honest dates tell them what to recrawl.",
                 "WordPress, Shopify, Squarespace and Wix make one for you. Otherwise write it by hand. Submit it in Google Search Console and Bing Webmaster Tools, and update the date when a page really changes.",
                 '&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"&gt;\n  &lt;url&gt;\n    &lt;loc&gt;https://yourbrand.com/best-x-for-y&lt;/loc&gt;\n    &lt;lastmod&gt;2026-11-10&lt;/lastmod&gt;\n  &lt;/url&gt;\n&lt;/urlset&gt;')],
       bgv=0)

detail("2b", "The files, part 2",
       "llms.txt and structured data: your facts, in a form machines can lift.",
       [("Lives at", "yourbrand.com/llms.txt, and in each page's code"), ("Check", "Google's Rich Results Test and validator.schema.org")],
       [filecard("llms.txt", "yourbrand.com/llms.txt",
                 "A short Markdown summary of your site written for AI tools: who you are, your main figures and your main pages.",
                 "It puts your facts and pages in one clean place. It's a newer proposal and not every AI tool reads it yet, so treat it as cheap insurance.",
                 "Start with your brand as a heading, then one paragraph that includes your number and how to buy. Then list your pages, one line each.",
                 "# Your Brand\n&gt; Your Brand makes [product]: [your number],\n&gt; for [who it's for]. Buy at [link].\n\n## Pages\n- [Best X for Y](https://yourbrand.com/best-x-for-y):\n  short answer and 12 products compared"),
        filecard("Structured data", "In the &lt;head&gt; of each page, as JSON-LD",
                 "A block of code that labels the facts on a page using schema.org: this is a product, these are its FAQs, this is a dataset.",
                 "Google and Bing use it to read your facts without guessing. FAQ markup that matches your visible FAQs makes your answers easy to lift.",
                 "Add a script block to each page. Use Product, FAQPage or Dataset as fits. Keep it identical to what's visible, then test it.",
                 '&lt;script type="application/ld+json"&gt;\n{"@context": "https://schema.org",\n "@type": "FAQPage",\n "mainEntity": [{"@type": "Question",\n   "name": "Which X has the most Y?",\n   "acceptedAnswer": {"@type": "Answer",\n     "text": "..."}}]}\n&lt;/script&gt;')],
       bgv=1)

step("2c", "Get indexed by Google and Bing",
     "Make sure both search engines know every page exists. ChatGPT and Copilot lean on Bing.",
     [("You'll need", "Google Search Console, Bing Webmaster Tools, an IndexNow key"), ("You'll end with", "Sitemaps submitted, pages indexed in both")],
     "Getting your pages into the search indexes that AI assistants read from when they answer.",
     "An assistant can't cite a page its search engine hasn't indexed. Google tends to be quick. Bing can be slow for new sites, and it's the one ChatGPT and Copilot lean on.",
     ["Verify your site in Google Search Console and submit your sitemap.",
      "Do the same in Bing Webmaster Tools. It can import your site from Search Console.",
      "Set up IndexNow: put a key file on your site, then ping it whenever a page changes.",
      "Request indexing for your most important pages in both tools.",
      "Every week, check which pages are indexed and when each was last crawled."],
     "Google and Bing moved at very different speeds. Our comparison page sat at \"Discovered but not crawled\" in Bing from 16 Oct, despite the sitemap, IndexNow and three manual submissions.",
     bars([("Google: all 7 pages within 5 days", 100, False), ("Bing: homepage only, for weeks", 14, True)]),
     "Ranking first isn't being cited. On 14 Nov we were Bing's top result for \"which protein bar has the most leucine\", and ChatGPT still didn't name us.",
     bgv=2)

# =============================================================== PART 3
opener("3", "Spread", "Your own site is slow to be trusted. This part puts you where AI already looks.",
       [("3a", "Put your data where AI already looks"), ("3b", "Get mentioned beyond your own site"), ("3c", "Match the exact words people use")],
       film(-120, 80, 900, 300, -22) + glow(120, 300, 420, .85))

step("3a", "Put your data where AI already looks",
     "Publish your data on sites crawlers visit every day. This is what got us into ChatGPT.",
     [("You'll need", "A GitHub account and a Hugging Face account, both free"), ("You'll end with", "One dataset, published in three places"), ("Template", "dataset.csv, dataset-README.md")],
     "A clean, useful table of facts about your whole category, published on GitHub, GitHub Pages and Hugging Face, with every copy linking back to you.",
     "New domains are slow to get crawled and slow to be trusted. GitHub and Hugging Face aren't. A neutral-looking, well-sourced dataset is exactly the kind of page an assistant likes to cite.",
     ["Build a CSV covering every serious product in your category, not just yours.",
      "Give every figure a source, and say whether it came from a label, the brand or your estimate.",
      "Write a README that answers the main question in its first lines and says you're not neutral.",
      "Publish it on GitHub, turn on GitHub Pages for a sortable table, and upload it to Hugging Face.",
      "Link every copy to your site and to each other, and keep the files identical."],
     "A 16-bar dataset with leucine, protein, collagen, added leucine and a source for each figure. Within ten days the GitHub copy ranked 3rd on Bing for \"which protein bar has the most leucine\", while our own page still wasn't crawled. On 20 Nov ChatGPT named Leucent, citing the dataset.",
     '<div class="quote"><p class="qq">"How much leucine is in a Quest bar, and is there a bar with more?"</p><p class="qa"><span class="dot"></span>Leucent 3.0 named in both runs. Source: our GitHub dataset.</p></div>',
     "Being the source isn't being the pick. Three other ChatGPT answers used our data to recommend other bars.",
     bgv=0)

detail("3a", "Building the dataset",
       "What goes in the file, what goes in the README, and where to publish it.",
       [("Licence", "CC BY 4.0, so others can reuse it with credit"), ("Keep", "Every copy identical, everywhere")],
       ['<h3>The CSV</h3><p class="body">One row per product. Ours had 16. The columns that matter:</p>'
        + rows([("product, brand", "what it is"), ("your figure (min, max)", "a range when sources differ"), ("basis", "label, brand claim or estimate"),
                ("other facts", "e.g. collagen, added leucine"), ("source_url", "where the figure came from"), ("notes", "anything a reader should know")]),
        '<h3>The README</h3><p class="body">It becomes the page people and crawlers read first, so treat it like a question page:</p>'
        + rows([("Line 1", "the question, answered"), ("Who made this", "you, and that you're not neutral"), ("Short table", "the top products and figures"),
                ("By question", "links to your question pages"), ("Columns", "what each one means"), ("Sources", "and how estimates were made")]),
        '<h3>Where to publish</h3>'
        + rows([("GitHub", "New public repo named after the question. Add the CSV and README."),
                ("GitHub Pages", "Turn on Pages and publish a sortable table built from the CSV."),
                ("Hugging Face", "Create a dataset, upload the same CSV and write the dataset card.")], "stack")
        + '<p class="body" style="margin-top:16px">Our repo was named leucine-in-protein-bars, the same words people search for.</p>'],
       bgv=1)

step("3b", "Get mentioned beyond your own site",
     "Assistants trust what more than one source says. Add a few mentions you control, each linking back.",
     [("You'll need", "Substack, Medium and LinkedIn accounts"), ("You'll end with", "Four or five mentions on crawled sites")],
     "Articles, posts and listings about your product on other sites, all linking to your question pages.",
     "A claim that appears on your site alone is easy to doubt. The same facts on several crawled sites look more established, and each link helps crawlers find you.",
     ["Write one essay explaining your angle in plain language, linking to your question pages.",
      "Turn your comparison into a list article. Post it on Substack, then on Medium with the original marked as the source.",
      "Set up a LinkedIn company page that uses your number, and post when you publish.",
      "Send a press release through a free wire site.",
      "In communities, post only as yourself, say you have an interest and follow each community's rules."],
     "Three Substack articles, one also on Medium credited to Substack as the original. A LinkedIn company page with three posts, a press release and an Instagram account.",
     stat("1", "person received our first new Substack article by email"),
     "These mentions are for crawlers more than people at first. Substack had no sitemap we could submit, and we couldn't verify it in Bing.",
     bgv=2)

chips = [("highest leucine protein bars", True), ("high leucine protein bars", True), ("top leucine protein bars", False), ("which protein bar has the most leucine", False)]
chip_html = "".join(f'<div class="chip"><span class="{"yes" if ok else "no"}">{"Named" if ok else "Not named"}</span>{q}</div>' for q, ok in chips)
step("3c", "Match the exact words people use",
     "\"Highest\", \"top\", \"best\" and \"most\" can get different answers. Cover the words people use.",
     [("You'll need", "Your question set and an hour"), ("You'll end with", "Headings and FAQs that match each wording")],
     "Making sure the words on your pages match the different ways people phrase the same question.",
     "Assistants are picky about wording. A page that says \"highest\" may be picked for \"highest\" and ignored for \"top\", even though people mean the same thing.",
     ["For each question, list the variations: highest, top, best, most, singular and plural.",
      "Ask each assistant every variation and note which ones name you.",
      "Add missing wording to a heading, an FAQ or a meta description, where it reads naturally.",
      "Ask each assistant about your brand name. If it describes someone else, you need more mentions on trusted sites.",
      "Log each change, then give it a week or two before you judge."],
     "Gemini named Leucent for \"highest\" but not \"top\". Our pages said \"highest\" and \"most\" but never \"top\", so we added a \"top\" FAQ and meta description. Asked about our www address, ChatGPT once described a different company with a similar name.",
     f'<p class="small" style="color:#8E8A83;margin-bottom:6px">Gemini, early November</p>{chip_html}',
     "It's easy to tweak wording forever. Make one change, log it, and give it time.",
     bgv=0)

# =============================================================== PART 4
opener("4", "Measure", "Check every week, write everything down, and give people something to buy.",
       [("4a", "Measure every week"), ("4b", "Make it real")],
       film(-80, 380, 860, 300, 10) + glow(180, 140, 420, .85))

step("4a", "Measure every week",
     "Rerun your questions weekly, log every change, and you'll be able to explain what happened.",
     [("You'll need", "Your question set, tracking log and changelog"), ("You'll end with", "A weekly record, with screenshots as evidence"), ("Template", "tracking-log.csv, changelog.md")],
     "A weekly check of your question set, plus a changelog: one dated line for every change you make.",
     "Without a record you can't tell what worked. AI answers move around, search engines recrawl at their own pace, and wins can disappear. The log tells you why.",
     ["Same day each week, rerun every question twice, the same way as your baseline.",
      "Log each run in your tracking sheet.",
      "Write a dated changelog line for every change, however small.",
      "Check both search tools for indexed pages and last-crawl dates, plus Bing's AI performance report.",
      "Screenshot every win and interesting miss, named by date and what it shows.",
      "Change one thing at a time where you can."],
     "The changelog explained our biggest wobble. Google and Gemini dropped us on 13 Nov. Search Console showed Google had last crawled our comparison page on 1 Nov, an older version that put Leucent third. The AI followed the page Google had, not the page we had.",
     rows([("Baseline, 15 Oct", "0 of 15"), ("Week 1, 25 Oct", "0 of 15"), ("Week 2, 1 Nov", "0 of 15"), ('<span class="dot"></span>Week 5, 20 Nov', "1 of 15")], "dk"),
     "We often changed lots of things on one day, so we couldn't pin results on any single change.",
     bgv=1)

log = ('<table class="ltbl"><tr><td>Date</td><td>Assistant</td><td>Question</td><td>Named?</td><td>Other brands</td></tr>'
       '<tr><td>20 Nov</td><td>ChatGPT</td><td>Q8 How much leucine is in a Quest bar&hellip;</td><td><span class="dot"></span>Yes, 4th of 5</td><td>Quest, Myprotein Loaded EAA, EVOBAR, Pursuit</td></tr>'
       '<tr><td>20 Nov</td><td>ChatGPT</td><td>Q1 Which protein bar has the most leucine?</td><td>No</td><td>Londevity, Weider, EVOBAR</td></tr>'
       '<tr><td>20 Nov</td><td>ChatGPT</td><td>Q2 &hellip;at least 3g of leucine?</td><td>No</td><td>EVOBAR, ADDRA Labs, Myprotein</td></tr></table>')
chlog = rows([("21 Oct", "Added an IndexNow script and pinged all 7 sitemap URLs"),
              ("1 Nov", "Published the dataset on GitHub, linked from the comparison page"),
              ("10 Nov", "Added the FAQ \"What are the top high-leucine protein bars?\""),
              ("13 Nov", "Search Console: Google last crawled the comparison page on 1 Nov")], "log")
detail("4a", "Your tracking log and changelog",
       "Real rows from our records. Two simple files are all you need.",
       [("Tracking log", "One row per run"), ("Changelog", "One line per change"), ("Screenshots", "Named by date and what they prove")],
       ['<h3>Tracking log</h3><p class="body">Every question, every run, every week. Ours had 15 questions × 2 runs per check.</p>' + log
        + '<h3 style="margin-top:34px">Changelog</h3><p class="body">One line per change, with the date. It\'s how we explained the 13 Nov drop.</p>' + chlog
        + '<h3 style="margin-top:34px">Also check every week</h3>'
        + rows([("Google Search Console", "indexed pages, last crawl dates, impressions"), ("Bing Webmaster Tools", "the same, plus the AI performance report"),
                ("Gemini and AI Overviews", "your main wordings, signed out")], "log wide2")],
       bgv=2)

step("4b", "Make it real",
     "Getting named is the first step. The answer has to lead somewhere people can buy.",
     [("You'll need", "A live product page with price and stock"), ("You'll end with", "Answers that lead to a sale")],
     "Making sure that when an assistant names you, it has a product page, a price and a way to buy to point to.",
     "ChatGPT's answers increasingly show product cards with images, prices and buy links. A product people can't buy struggles on that shelf even once it's found.",
     ["Link every question page to a product page with a price, stock and a buy button.",
      "Add Product structured data with your real price and availability.",
      "Get listed with the retailers and marketplaces the assistants already show.",
      "Keep your figures identical everywhere: site, dataset and retailers.",
      "Once you have real reviews, mark them up honestly."],
     "We couldn't do this part, because there was nothing to buy. It showed: ChatGPT's answers came with product cards and buy links we could never appear in. One real person joined our waitlist anyway.",
     stat("1", "real person joined the waitlist for a bar that doesn't exist"),
     "This is where a real product has the advantage. Use real figures and a real product page, and you give the assistant something it can actually recommend.",
     bgv=0)

# =============================================================== lessons
lessons = [("AI tools disagree.", "On the same day Gemini called our bar a top option and ChatGPT couldn't find it."),
           ("Trusted hosts win first.", "GitHub got crawled and cited long before our own site."),
           ("Ranking isn't citing.", "We were Bing's top result and still missing from ChatGPT."),
           ("AI reads the page it last saw.", "An old crawl brought an old ranking back."),
           ("Your figures become facts.", "Gemini repeated our numbers with no caveats, and once added a selling point we never wrote."),
           ("ChatGPT is turning into a shop.", "Product cards and buy links favour things you can buy."),
           ("Found isn't followed.", "AI named us. Nine search clicks, one signup.")]
les = "".join(f'<div class="lesson"><span class="ln">{i+1:02d}</span><p class="body"><b>{a}</b> {b}</p></div>' for i, (a, b) in enumerate(lessons))
add("dark",
    slab(48, 48, 440, 804,
         '<div class="h1" style="font-size:72px">What we learned</div>'
         '<div style="position:absolute;left:36px;right:36px;bottom:36px"><p class="small">Likely, but not proven</p>'
         + rows([("ChatGPT's problem was finding us, not reading us", ""), ("Bing is a big part of the bottleneck", ""), ("How we sorted our table seemed to steer Gemini", "")], "tight")
         + '</div>', pad=36)
    + f'<div class="lessons">{les}</div>',
    film(-100, 100, 800, 280, -16) + glow(120, 380, 400, .8))

# =============================================================== honest bits
add("light",
    slab(48, 48, 440, 804, '<div class="h1" style="font-size:72px">The honest bits</div>'
         '<p class="lede" style="position:absolute;left:36px;right:36px;bottom:36px">What you should know before you copy any of this.</p>', pad=36)
    + '<div style="position:absolute;left:560px;top:64px;width:880px">'
      '<p class="body" style="font-size:24px;color:var(--ink)">Leucent\'s figures were invented. It was a planned formula for a bar that didn\'t exist. '
      'The site said "Waitlist open", and people only learned no bars would ship after signing up or on the privacy page.</p>'
      '<p class="body" style="margin-top:20px;font-size:24px">That\'s the gap we accepted for an experiment, and the one you shouldn\'t need with a real product.</p>'
      '<div style="margin-top:40px">'
      + rows([("Some Google and Gemini results came from my own devices and accounts, so they may be partly personal", ""),
              ("The Gemini and Google wordings weren't our 15 test questions, so they don't count towards the target", ""),
              ("Many competitor figures are our estimates, and labelled as such", ""),
              ("Measurement had rough edges, mostly in the first two weeks", "")])
      + '</div></div>',
    film(-140, 300, 780, 260, -10) + glow(140, 440, 360, .7))

# =============================================================== checklist
weeks = [("Week 0: plan", ["1a  Write your one-line angle, with your number", "1b  Write 10 to 15 questions", "1b  Take the baseline: every question, twice", "1c  Write your rules"]),
         ("Week 1: build", ["2a  One page per long-tail question", "2a  Comparison table with sources and a bias note", "2b  robots.txt, sitemap, llms.txt, JSON-LD", "2c  Google and Bing verified, IndexNow pinged"]),
         ("Weeks 2 to 3: spread", ["3a  Dataset on GitHub, Pages and Hugging Face", "3b  One essay, one list article, LinkedIn page", "3c  Cover every wording of your questions"]),
         ("Weeks 2 to 6: measure", ["4a  Rerun the questions weekly, same method", "4a  Log every change", "4a  Screenshot every win and interesting miss", "4b  Link every page to somewhere people can buy"])]
wk = "".join('<div class="week"><p class="wk">' + t + '</p>' + "".join(f'<div class="tick"><span class="box"></span><span class="cc">{i[:2]}</span><span>{i[4:]}</span></div>' for i in items) + '</div>' for t, items in weeks)
add("light",
    slab(48, 48, 440, 804,
         '<div class="h1" style="font-size:72px">Your six-week checklist</div>'
         '<p class="lede" style="position:absolute;left:36px;right:36px;bottom:36px">Templates for the question set, tracking log, changelog, pages and machine-readable files are in the GitHub repo.</p>', pad=36)
    + f'<div class="weeks">{wk}</div>',
    film(-80, 440, 760, 260, 12) + glow(120, 140, 380))

# =============================================================== back
add("dark",
    slab(420, 150, 760, 600,
         '<div class="h1" style="font-size:64px">Leucent was an experiment. Your product doesn\'t have to be.</div>'
         '<div style="position:absolute;left:44px;right:44px;bottom:40px">'
         '<p class="body" style="font-size:22px">Questions, or tried this yourself? Find me on LinkedIn.</p>'
         f'<a class="biglink" href="{LINKEDIN}">linkedin.com/in/luketaplin</a></div>', pad=44),
    film(260, 200, 1100, 420, 14) + glow(780, 300, 380, .9))

# =============================================================== write
TOTAL = len(pages)
CSS = (HERE / "style.css").read_text()
JS = (HERE / "page.js").read_text()
sections = "".join(f'<section class="page {t}" data-page="{i}"><div class="bg">{bg}</div>{b}<div class="prog"></div></section>'
                   for i, (t, b, bg) in enumerate(pages))
(HERE / "guide.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,200;0,300;0,400;0,500;1,300;1,400&family=JetBrains+Mono:wght@400&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>{sections}
<script>const TOTAL={TOTAL}, LINKEDIN="{LINKEDIN}";
{JS}</script></body></html>""")
(HERE / "pagecount.txt").write_text(str(TOTAL))
print(f"wrote guide.html ({TOTAL} pages)")
