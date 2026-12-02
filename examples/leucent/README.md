# The Leucent experiment: the real records

Leucent 3.0 was a protein bar that didn't exist, built to test whether ChatGPT would recommend an unknown brand with no ad spend. These are the actual files from the experiment, 15 October to 20 November 2026.

| File | What it is |
|---|---|
| [questions.csv](questions.csv) | The 15 fixed questions: 8 long-tail, 3 middle, 4 controls |
| [tracking/](tracking) | Every ChatGPT run at baseline, week 1, week 2 and week 5, with the brands named and notes |
| [timeline.md](timeline.md) | What we changed and when, and what happened next |
| [site/llms.txt](site/llms.txt) | The site's llms.txt as it was at the end (GitHub links in it use my old username, lukeytm) |
| [site/robots.txt](site/robots.txt) | The site's robots.txt, welcoming every search and AI crawler |
| [The dataset](https://github.com/luketaplin/leucine-in-protein-bars) | The 16-bar leucine dataset that ChatGPT ended up citing (separate repo, also on [Hugging Face](https://huggingface.co/datasets/Luketaplin/leucine-in-protein-bars)) |

## Reading the tracking logs

Columns: date, model, mode, search setting, location, question number, question, whether Leucent was named, its position, the other brands named, and notes. Each question was asked twice per check (the baseline used 16 runs while we settled the method).

Weeks 3 and 4 weren't run as full checks. Weeks 1 and 2 pre-filled questions through a link rather than typing them, which we changed for week 5.

## A note on the figures

Leucent's nutrition figures were invented, because the bar didn't exist. Competitor figures in the dataset came from labels, brand pages and retailer listings, or were our estimates, and each is labelled with its basis.
