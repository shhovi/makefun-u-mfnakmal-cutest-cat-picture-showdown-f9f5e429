# Cutest Cat Picture Showdown — kitten in a box

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/shhovi/makefun-u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/shhovi/makefun-u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the make.fun bounty "Cutest Cat Picture Showdown": https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429

Join make.fun: https://make.fun/?ref=kjey9p15

## What it does

`draw_image.py` (Python + PIL only, no external images, no network) draws an original
picture of a chubby orange kitten squeezed into a too-small cardboard box, paws draped
over the edge, tongue out, under warm light with a few floating hearts. It renders at
2048x2048 and downscales to `entry.png` at 1024x1024.

`main.ts` (Node standard library only) validates `entry.png` — PNG signature, at most
1 MiB, at most 1024x1024 — then copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`
(default `/output/entry.png`) and exits 0.

## Run

```sh
python3 draw_image.py
node main.ts
```
