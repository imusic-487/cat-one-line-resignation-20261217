# The Cat's One-Line Resignation Letter

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/imusic-487/cat-one-line-resignation-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/imusic-487/cat-one-line-resignation-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A house cat formally resigns its job of living with its human, in a single
line of at most 25 words. The neighbor's salmon offer turns out to be the
better contract: no 6 a.m. yowling, no litter-box diplomacy, and no
affection that gets pretended away.

## How to run

Requires Python 3.13 (standard library only).

```sh
python3 main.py
```

This writes the one-line entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt` when the variable is unset). If that location
cannot be written, `entry.txt` is written beside `main.py` instead. The
output is deterministic: every run produces byte-identical content.
