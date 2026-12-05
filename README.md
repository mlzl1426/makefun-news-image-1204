# Friday 4 December 2026 — The World in One Image

42 dated stories, 12 regions, 12 drawn scenes, a world map and a date check — Friday 4 December 2026.

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mlzl1426/makefun-news-image-1204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/mlzl1426/makefun-news-image-1204/reward.svg)](https://make.fun/bounty/news-image-20261204)

## What the image shows

One 1024x1024 picture summing up Friday 4 December 2026:

- A date-check calendar proving 4 December 2026 is a Friday, with late-evening stories included.
- "The day in five lines": the Sarov blast, the Papua toll, the evening Bitcoin flash crash, the US jobs fall, and the first month past 2C.
- A world map with numbered pins matching the story cards.
- 12 drawn scenes (Sarov atom, Gambia ballot marble, Havana leaflet plane, Bitcoin crash chart, Nvidia chip, blocked arch gavel, 2.05C thermometer, shipping CO2, Poland air defence, Beirut roadblock, cricket stumps, Sydney sun).
- 42 numbered story cards, each with its region and source (AP, Reuters, BBC, WSJ, POLITICO, CNN, Copernicus, ESPNcricinfo and others), spanning Russia, Europe, the Middle East, Africa, Asia, the Americas, Oceania and global climate/science.
- A Friday-close markets ticker (Nasdaq, S&P 500, Dow, FTSE 100 record, Nikkei, Bitcoin, gold, Brent, WTI).

## How it was built

`draw_news.py` draws the whole image with PIL shapes and DejaVu text — no downloads, no network. `main.ts` (Node 22, standard library only) copies `entry.png` to the output directory and checks the picture limits (PNG, at most 1 MiB, at most 1024x1024).

Run it locally:

```
python3 draw_news.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
