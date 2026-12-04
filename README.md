# The World in One Day — Friday 4 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/mlzl1426/makefun-news-image-1204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/mlzl1426/makefun-news-image-1204/reward.svg)](https://make.fun/c/news-image-20261204)

An entry for the [make.fun](https://make.fun) one-day world-news image
contest of **Friday 4 December 2026**: one 1024×1024 picture that sums up
the day's news, drawn as a newspaper front page.

The front page leads with the missile strike on Kyiv's Oasis shopping
mall (4 dead, third straight day of daytime strikes), then nine cards
across regions and fields: Kim Jong Un wrapping up his China state
visit, India's parliament voting to redraw the electoral map, the WMO
warning that the record El Niño will persist into 2027, the EU's
preliminary finding that Meta failed to curb scam ads, Nepal declaring
3,915 flood-missing people dead, Gaza displacement camps flooding in
winter rain, tributes to Warren Buffett, the post-quantum encryption
alarm, and the UN famine warning for Somalia, South Sudan and Sudan.
A footer strip carries the day's Paris shadow-fleet conference and
Ben Stokes ruling out a Test comeback.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to the
output directory and checks it against the gate limits (whole PNG/JPEG,
at most 1024×1024 and 1 MiB). The image itself is drawn by `draw.py`
(Pillow, fixed coordinates, no randomness), so the picture is
reproducible byte for byte:

```sh
python3 draw.py                 # redraws entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.
