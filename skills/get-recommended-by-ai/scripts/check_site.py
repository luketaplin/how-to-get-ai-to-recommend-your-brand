#!/usr/bin/env python3
"""Check how readable a site is for search and AI crawlers.

Usage:
  python3 check_site.py https://yourbrand.com                 # live site
  python3 check_site.py https://yourbrand.com --page /pricing # also check specific pages
  python3 check_site.py path/to/site-folder                   # local build (robots.txt, sitemap.xml, llms.txt, *.html)
  python3 check_site.py path/to/page.html                     # one drafted page
  python3 check_site.py https://yourbrand.com --only-pages --page /a --page /b   # just these pages, no site-wide checks

Pass several --page flags in one run rather than running it once per page.

Checks:
  robots.txt  which search and AI crawlers are blocked, from the homepage and from
              pages in the sitemap (Google-style matching: * and $ wildcards,
              longest rule wins, Allow wins ties)
  crawlers    (live sites) fetches the homepage as each crawler and as a browser,
              to catch CDN or firewall blocks that robots.txt can't show
  sitemap     URLs and dates, including sitemap index files
  llms.txt    heading, summary, links (live sites: tests each link, flags other domains)
  pages       title and meta description length, canonical, JSON-LD types, rating markup
              (nested too) and whether its review count is visible, price 0, Lorem ipsum,
              unfilled [placeholders], text in raw HTML
Standard library only. Prints a plain report.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

SEARCH_BOTS = ["OAI-SearchBot", "ChatGPT-User", "Bingbot", "Googlebot", "PerplexityBot", "Claude-SearchBot"]
TRAINING_BOTS = ["GPTBot", "Google-Extended", "ClaudeBot", "Applebot-Extended", "CCBot"]
UA = "get-recommended-by-ai-checker/1.1"
PROBE_UAS = {  # real-looking user agents, used only to see how the server responds
    "browser": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "OAI-SearchBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot",
    "GPTBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.2; +https://openai.com/gptbot",
    "Bingbot": "Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "PerplexityBot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
}


# ---------------------------------------------------------------- fetching
def get(url, ua=UA, timeout=15):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": ua})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)


def fetch(base, path):
    """Return (status, text) for a path on a URL or in a local folder."""
    if base.startswith("http"):
        return get(base.rstrip("/") + path)
    if path.startswith("http"):
        path = urlparse(path).path or "/"
    p = Path(base) / path.lstrip("/")
    if path in ("", "/"):
        p = Path(base) / "index.html"
    elif p.is_dir():
        p = p / "index.html"
    elif not p.exists() and not p.suffix:
        p = p.with_suffix(".html")
    return (200, p.read_text("utf-8", "replace")) if p.exists() else (404, "")


# ---------------------------------------------------------------- robots.txt
def robots_groups(text):
    """Parse robots.txt into {agent_lower: [(directive, path), ...]}."""
    groups, agents, last_was_agent = {}, [], False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, val = [s.strip() for s in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if not last_was_agent:
                agents = []
            agents.append(val.lower())
            groups.setdefault(val.lower(), [])
            last_was_agent = True
        elif key in ("allow", "disallow"):
            for a in agents:
                groups[a].append((key, val))
            last_was_agent = False
        else:
            last_was_agent = False
    return groups


def rules_for(groups, bot):
    """The group that applies to a bot: its own name, else '*'."""
    return groups.get(bot.lower(), groups.get("*", []))


def _match(pattern, path):
    """Google-style: * matches anything, trailing $ anchors the end."""
    if not pattern:
        return False
    rx = re.escape(pattern).replace(r"\*", ".*")
    if rx.endswith(r"\$"):
        rx = rx[:-2] + "$"
    return re.match(rx, path) is not None


def allowed(rules, path):
    """Longest matching rule wins; Allow wins a tie; no match means allowed."""
    best = None
    for d, p in rules:
        if d == "disallow" and p == "":
            continue  # empty Disallow allows everything
        if _match(p, path):
            key = (len(p), d == "allow")
            if best is None or key > best[0]:
                best = (key, d)
    return best is None or best[1] == "allow"


def homepage_blocked(groups, bot):
    return not allowed(rules_for(groups, bot), "/")


# ---------------------------------------------------------------- sitemap
def sitemap_urls(base, text, depth=0):
    """Return (urls, n_with_lastmod, n_child_sitemaps). Follows up to 5 child sitemaps."""
    if "<sitemapindex" in text and depth == 0:
        children = re.findall(r"<loc>\s*([^<]+?)\s*</loc>", text)
        urls, dated = [], 0
        for child in children[:5]:
            st, t = get(child) if child.startswith("http") and base.startswith("http") else fetch(base, urlparse(child).path)
            if st == 200:
                u, d, _ = sitemap_urls(base, t, depth + 1)
                urls += u
                dated += d
        return urls, dated, len(children)
    return re.findall(r"<loc>\s*([^<]+?)\s*</loc>", text), len(re.findall(r"<lastmod>", text)), 0


# ---------------------------------------------------------------- pages
class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.desc, self.canonical = "", None, None
        self.canonicals = []
        self.jsonld, self.text, self._in = [], [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in = "title"
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.desc = a.get("content", "")
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canonical = self.canonical or a.get("href")
            self.canonicals.append(a.get("href"))
        elif tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._in = "jsonld"
        elif tag in ("script", "style", "noscript"):
            self._in = "skip"

    def handle_endtag(self, tag):
        if tag in ("title", "script", "style", "noscript"):
            self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "jsonld":
            self.jsonld.append(data)
        elif self._in is None and data.strip():
            self.text.append(data.strip())


def jsonld_types(blobs):
    """Top-level types, plus every rating/review block found anywhere (nested included)."""
    types, ratings = [], []

    def walk(node, top):
        if isinstance(node, list):
            for n in node:
                walk(n, top)
        elif isinstance(node, dict):
            t = node.get("@type")
            tl = t if isinstance(t, list) else [t] if t else []
            if top:
                types.extend(tl)
            if any(x in ("AggregateRating", "Review") for x in tl):
                ratings.append(node)
            for k, v in node.items():
                if k == "@graph":
                    walk(v, True)
                elif isinstance(v, (dict, list)):
                    walk(v, False)

    for b in blobs:
        try:
            walk(json.loads(b), True)
        except Exception:
            types.append("INVALID JSON")
    return types, ratings


def check_html(label, html, out):
    out.append(f"\nPage {label}")
    p = PageParser()
    p.feed(html)
    words = len(" ".join(p.text).split())
    title = p.title.strip()
    if not title:
        out.append("  FAIL  title: missing")
    else:
        out.append(f"  {'OK  ' if len(title) <= 65 else 'WARN'}  title: {title[:90]}"
                   + ("" if len(title) <= 65 else f" ({len(title)} characters; search results cut titles after about 60)"))
    if p.desc is None:
        out.append("  FAIL  no meta description")
    else:
        n = len(p.desc)
        out.append(f"  {'OK  ' if n <= 155 else 'WARN'}  meta description: {n} characters{'' if n <= 155 else ' (over 155; Bing flags this)'}")
    canon_bad = (not p.canonical) or ("[" in p.canonical)
    out.append(f"  {'WARN' if canon_bad else 'OK  '}  canonical: {p.canonical or 'missing'}"
               + (" (contains a placeholder)" if p.canonical and "[" in p.canonical else ""))
    if len(set(p.canonicals)) > 1:
        out.append(f"  FAIL  {len(p.canonicals)} canonical tags pointing to different pages: {', '.join(dict.fromkeys(p.canonicals))}. Search engines may index the wrong one or none")
    types, ratings = jsonld_types(p.jsonld)
    out.append(f"  {'OK  ' if types and 'INVALID JSON' not in types else 'WARN'}  structured data: {', '.join(types) if types else 'none found'}")
    visible_text = " ".join(p.text)
    for r in ratings:
        val, cnt = str(r.get("ratingValue", "")), str(r.get("reviewCount", r.get("ratingCount", "")))
        shown = bool(cnt) and re.search(rf"\b{re.escape(cnt)}\b", visible_text)
        out.append(f"  WARN  rating markup: {r.get('@type')} {val or '?'}"
                   + (f" from {cnt} reviews" if cnt else "")
                   + ("" if shown else ": the review count isn't visible on the page")
                   + ". Ratings must come from real reviews shown on the page, or search engines can penalise it")
    prices = re.findall(r'"price"\s*:\s*"?(0(?:\.0+)?)"?\s*[,}]', " ".join(p.jsonld))
    if prices:
        out.append("  WARN  structured data gives a price of 0: an assistant may tell people it's free")
    if re.search(r"lorem ipsum", html, re.I):
        n = len(re.findall(r"lorem ipsum", html, re.I))
        out.append(f"  WARN  'Lorem ipsum' template text in the page code ({n}x). Crawlers read it even if visitors don't see it")
    visible = " ".join(p.text + [p.title, p.desc or "", p.canonical or ""] + p.jsonld)
    holes = re.findall(r"\[[^\[\]\n]{1,60}\]", visible)
    holes = [h for h in holes if re.search(r"[A-Za-z_]", h) and not h.startswith(('["', "[{"))]
    if holes:
        distinct = list(dict.fromkeys(holes))
        out.append(f"  WARN  {len(holes)} unfilled [placeholders] ({len(distinct)} different), e.g. {', '.join(distinct[:3])}: replace them before publishing")
    out.append(f"  {'OK  ' if words >= 150 else 'WARN'}  text in raw HTML: about {words} words"
               + ("" if words >= 150 else " (crawlers may see little; is content rendered by JavaScript or in images?)"))


def short_list(items, n=3):
    items = list(dict.fromkeys(items))
    return ", ".join(items[:n]) + (f" and {len(items) - n} more" if len(items) > n else "")


# ---------------------------------------------------------------- main
def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help", "help"):
        print(__doc__)
        return
    base = args[0]
    extra = [args[i + 1] for i, a in enumerate(args) if a == "--page" and i + 1 < len(args)]
    only_pages = "--only-pages" in args
    out = []

    # Single drafted page
    if not base.startswith("http") and Path(base).is_file():
        check_html(Path(base).name, Path(base).read_text("utf-8", "replace"), out)
        print("\n".join(out))
        return

    out.append(f"Checking {base}")
    if only_pages:
        for path in extra:
            st, html = fetch(base, path)
            if st != 200:
                out.append(f"\nPage {path}\n  FAIL  not reachable (status {st})")
            else:
                check_html(path, html, out)
        print("\n".join(out))
        return

    # robots.txt
    status, robots = fetch(base, "/robots.txt")
    out.append("\nrobots.txt")
    groups = {}
    if status != 200:
        out.append(f"  WARN  not found (status {status}). Crawlers will assume everything is allowed, but add one with a Sitemap line.")
    else:
        groups = robots_groups(robots)
        for bot in SEARCH_BOTS:
            b = homepage_blocked(groups, bot)
            out.append(f"  {'FAIL' if b else 'OK  '}  {bot} (search){' is BLOCKED: this stops citations' if b else ' allowed'}")
        for bot in TRAINING_BOTS:
            b = homepage_blocked(groups, bot)
            out.append(f"  {'INFO' if b else 'OK  '}  {bot} (training){' blocked (a choice, not an error)' if b else ' allowed'}")
        sm = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots)
        out.append(f"  {'OK  ' if sm else 'WARN'}  Sitemap line: {short_list(sm) if sm else 'missing'}")

    # sitemap
    status, sitemap = fetch(base, "/sitemap.xml")
    out.append("\nsitemap.xml")
    urls = []
    if status == 200:
        urls, dated, children = sitemap_urls(base, sitemap)
        if children:
            out.append(f"  OK    sitemap index with {children} child sitemaps; read {min(children, 5)}: {len(urls)} URLs, {dated} with lastmod dates")
        else:
            out.append(f"  {'OK  ' if urls else 'WARN'}  {len(urls)} URLs, {dated} with lastmod dates")
    else:
        out.append(f"  FAIL  not found (status {status})")

    # partial blocks: test real pages from the sitemap against each search bot's rules
    if groups:
        paths = list(dict.fromkeys([urlparse(u).path or "/" for u in urls] + extra))[:200]
        for bot in SEARCH_BOTS:
            if homepage_blocked(groups, bot):
                continue
            blocked = [p for p in paths if not allowed(rules_for(groups, bot), p)]
            if blocked:
                out.append(f"  WARN  {bot} is blocked from {len(blocked)} of {len(paths)} sitemap pages, e.g. {short_list(blocked)}")
        out.append("  NOTE  robots.txt can't show CDN or firewall blocks. " +
                   ("See the crawler check below." if base.startswith("http") else "Check your host's bot settings (e.g. Cloudflare) once live."))

    # crawler user-agent probe (live sites only)
    if base.startswith("http"):
        out.append("\nCrawler check (homepage fetched as each crawler)")
        browser, _ = get(base, PROBE_UAS["browser"])
        out.append(f"  INFO  as a browser: {browser}")
        for name, ua in PROBE_UAS.items():
            if name == "browser":
                continue
            st, _ = get(base, ua)
            bad = st in (401, 403, 429, 503) or (st is None) or (browser == 200 and st != 200)
            out.append(f"  {'FAIL' if bad else 'OK  '}  as {name}: {st}"
                       + (" (looks like a CDN/firewall block: check your host's bot settings)" if bad else ""))
        out.append("  NOTE  some firewalls also check the crawler's IP address, so a pass here isn't proof. Bing Webmaster Tools' URL inspection is the real test for Bingbot.")

    # llms.txt
    status, llms = fetch(base, "/llms.txt")
    out.append("\nllms.txt")
    if status == 200 and llms.strip():
        out.append(f"  {'OK  ' if llms.lstrip().startswith('# ') else 'WARN'}  starts with a # heading")
        has_summary = re.search(r"(?m)^>\s*\S", llms)
        out.append(f"  {'OK  ' if has_summary else 'WARN'}  has a > summary paragraph")
        links = re.findall(r"\]\((https?://[^)\s]+)\)", llms)
        out.append(f"  {'OK  ' if links else 'WARN'}  {len(links)} page links")
        if links and base.startswith("http"):
            host = urlparse(base).netloc.lower().removeprefix("www.")
            other = [u for u in links if urlparse(u).netloc.lower().removeprefix("www.") != host]
            if other:
                hosts = list(dict.fromkeys(urlparse(u).netloc for u in other))
                out.append(f"  WARN  {len(other)} links point to another domain ({', '.join(hosts[:4])}). Point them at your live site")
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=10) as pool:
                results = list(pool.map(lambda u: (u, get(u, timeout=8)[0]), links[:30]))
            broken = [f"{u} ({st})" for u, st in results if st is None or st >= 400]
            out.append(f"  {'WARN' if broken else 'OK  '}  links tested: {min(len(links), 30)}, broken: {len(broken)}"
                       + (f", e.g. {short_list(broken, 2)}" if broken else ""))
    else:
        out.append(f"  WARN  not found (status {status}). Optional, but cheap: see references/2b-machine-readable-files.md")

    # pages
    pages = ["/"] + extra
    if not base.startswith("http") and not (Path(base) / "index.html").exists():
        pages = extra or [f"/{f.name}" for f in sorted(Path(base).glob("*.html"))][:5]
        if not pages:
            out.append("\nPages\n  WARN  no HTML files found in the folder")
    for path in pages:
        st, html = fetch(base, path)
        if st != 200:
            out.append(f"\nPage {path}\n  FAIL  not reachable (status {st})")
        else:
            check_html(path, html, out)
    print("\n".join(out))


if __name__ == "__main__":
    main()
