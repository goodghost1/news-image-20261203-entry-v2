# News Image 3 December 2026

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/goodghost1/news-image-20261203-entry-v2/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/goodghost1/news-image-20261203-entry-v2/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world's news of **Thursday 3 December 2026**: 40 dated stories across 11 regions and 13 fields, led by Russia's strikes on Ukraine (17-19 killed, German embassy hit), the Senate passing the Epstein files bill, and Wall Street's mixed day (Dow 51,258).

Every story is dated 3 December 2026, with its outlet and a CONFIRMED / OFFICIAL / REPORTED badge, a "WHY IT MATTERS" line, a "THE DAY IN UTC" timeline, a "WHERE IT HAPPENED" region bar, and a "THE DAY IN NUMBERS" panel. All scenes are original drawn illustrations, not photographs.

## Files

- `entry.png` — the image, 1024x1024, under 1 MiB (rendered by `gen.py`)
- `gen.py` — draws the image from the verified 3 December 2026 story list
- `main.py` — stdlib-only entrypoint: validates `entry.png` (PNG, ≤1024x1024, ≤1 MiB, whole file) and copies it to `$MAKEFUN_OUTPUT_DIR`
- `LICENSE` — 0BSD

## Run locally

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
