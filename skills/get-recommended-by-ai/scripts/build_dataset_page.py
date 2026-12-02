#!/usr/bin/env python3
"""Turn a dataset CSV into a sortable GitHub Pages table with Dataset and FAQ markup.

Usage:
  python3 build_dataset_page.py data.csv out-folder \
      --title "Leucine in protein bars" \
      --site https://yourbrand.com \
      --repo https://github.com/you/your-dataset \
      [--hf https://huggingface.co/datasets/you/your-dataset] \
      [--faq faq.json]   # [{"q": "...", "a": "..."}], shown on the page and as FAQPage markup

Writes out-folder/index.html and copies the CSV beside it. Rows appear in CSV order
(put yours first if you like, with a bias note in the README); visitors can sort any column.
Standard library only.
"""
import argparse
import csv
import html
import json
import shutil
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("csv")
ap.add_argument("out")
ap.add_argument("--title", required=True)
ap.add_argument("--site", required=True)
ap.add_argument("--repo", required=True)
ap.add_argument("--hf")
ap.add_argument("--faq")
ap.add_argument("--description", default="")
a = ap.parse_args()

src = Path(a.csv)
rows = list(csv.DictReader(src.open(encoding="utf-8")))
cols = list(rows[0].keys()) if rows else []
faq = json.loads(Path(a.faq).read_text()) if a.faq else []
out = Path(a.out)
out.mkdir(parents=True, exist_ok=True)
shutil.copy(src, out / src.name)
e = html.escape
owner, name = a.repo.rstrip("/").split("/")[-2:]
pages_url = f"https://{owner}.github.io/{name}/"

desc = a.description or f"{a.title}: {len(rows)} products compared, with a source for every figure. Free CSV."
ld = [{
    "@context": "https://schema.org", "@type": "Dataset", "name": a.title, "description": desc,
    "url": pages_url, "sameAs": [u for u in (a.repo, a.hf, a.site) if u],
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "creator": {"@type": "Organization", "url": a.site},
    "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": pages_url + src.name}],
}]
if faq:
    ld.append({"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faq]})

head = "".join(f'<th data-i="{i}">{e(c)}</th>' for i, c in enumerate(cols))
body = "".join("<tr>" + "".join(
    f'<td><a href="{e(r[c])}" rel="nofollow">source</a></td>' if c == "source_url" and r[c] else f"<td>{e(r[c])}</td>"
    for c in cols) + "</tr>" for r in rows)
faq_html = "".join(f"<h3>{e(f['q'])}</h3><p>{e(f['a'])}</p>" for f in faq)
links = " · ".join(f'<a href="{e(u)}">{t}</a>' for t, u in (("Website", a.site), ("GitHub", a.repo), ("Hugging Face", a.hf)) if u)

(out / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(a.title)}</title><meta name="description" content="{e(desc[:155])}">
<link rel="canonical" href="{e(pages_url)}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:1100px;margin:40px auto;padding:0 20px;color:#1c1b19;background:#fbfaf7}}
table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;padding:8px;border-bottom:1px solid #e4e0d8}}
th{{cursor:pointer;user-select:none;background:#f3f0ea}}th:hover{{text-decoration:underline}}a{{color:#b4531f}}
</style></head><body>
<h1>{e(a.title)}</h1>
<p>{e(desc)} <a href="{e(src.name)}">Download the CSV</a>. Click a column to sort.</p>
<p>{links}</p>
<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>
{('<h2>Questions</h2>' + faq_html) if faq else ''}
<script>
document.querySelectorAll('th').forEach(th => th.onclick = () => {{
  const i = +th.dataset.i, tb = document.querySelector('tbody'), dir = th.dataset.dir = th.dataset.dir === 'asc' ? 'desc' : 'asc';
  const val = tr => {{ const t = tr.children[i].innerText.trim(), n = parseFloat(t); return isNaN(n) ? t.toLowerCase() : n; }};
  [...tb.rows].sort((a, b) => (val(a) > val(b) ? 1 : val(a) < val(b) ? -1 : 0) * (dir === 'asc' ? 1 : -1)).forEach(r => tb.appendChild(r));
}});
</script></body></html>""", encoding="utf-8")
print(f"wrote {out / 'index.html'} ({len(rows)} rows)")
