# Building the PDF

The guide is built from code: `build.py` holds all the copy and page layouts, `style.css` the design, and `page.js` the progress bar, frosted glass and grain.

```bash
python3 build.py      # writes guide.html
./render.sh           # bakes each page's background to a JPEG, then prints the PDF with Chrome
./check.sh /tmp/shots # optional: screenshots every page into 2x2 contact sheets for checking
```

Needs Python 3 and Google Chrome (macOS paths in the scripts; change `C=` for other systems). Fonts load from Google Fonts, so you need to be online.

Why the two-step render: the glass, glow and grain are blurred layers that make PDFs huge and look different across viewers. `render.sh` screenshots each page's background once, then prints the text over it as real, selectable text. The result is about 13 MB for 30 pages.

To preview a page with live effects: open `guide.html?mode=live&page=7` in Chrome.
