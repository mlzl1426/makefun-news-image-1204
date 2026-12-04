# Friday 4 December 2026: illustrated world front page — 32 sourced stories, 7 continents, Kyiv mourns, record El Niño, Kim returns

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mlzl1426/makefun-news-image-1204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/mlzl1426/makefun-news-image-1204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world's news of **Friday 4 December 2026**, drawn as a
newspaper front page: a Kyiv hero scene (Oasis mall strike, 4 dead, day of
mourning), two feature panels (Kim Jong Un returns home from China; record
El Niño, strongest since 1950), a numbers strip (62 Papua deaths, 22,500 Gaza
tents, $2.8bn famine gap, gold $3,750 / Brent $93), and 29 numbered story cards
— 32 sourced stories across 7 continents in all, every one dated Friday 4 Dec
and labelled with its source (Reuters, AP, AFP, UN, WMO, EU Commission,
RNZ Pacific, PACNEWS, ESPNcricinfo, and others).

## Layout

- `entry.png` — the 1024×1024 front page the judge sees.
- `draw.py` — deterministic Pillow script that draws `entry.png` from the
  story list; rerunning it reproduces the same bytes.
- `main.ts` — copies `entry.png` to the output directory and checks the
  gate limits (PNG/JPEG, ≤1 MiB, ≤1024×1024).

## Run locally

```sh
python3 draw.py          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
