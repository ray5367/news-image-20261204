# The World — 4 December 2026 in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ray5367/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ray5367/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper front page that sums up the world's news of Friday, 4 December 2026: Kim Jong Un returns home at dawn after his first state visit to China in 44 years, SpaceX flies twice in one day, Rocket Companies joins the S&P 500, India's central bank announces its rate decision, and Josh Addo-Carr switches NRL clubs.

Every story was verified against reports published on 4 December 2026 (Reuters, SpaceX, S&P Dow Jones Indices, Reserve Bank of India, NRL). Events from 1–3 December — the Epstein bill's passage, the UAE leaving the Sudan Quad, the Çorum earthquake, the India delimitation vote — were checked and deliberately left out: they are not 4 December news.

The image is drawn at build time by `gen_image.py` (Pillow, drawn shapes only — no photos) and committed as `entry.png`. The program itself is deterministic: `main.py` just copies `entry.png` to the output directory, so both runs write identical bytes, with no network.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png` (1024×1024 PNG).

Built for the [make.fun](https://make.fun/) news-image-20261204 bounty.
