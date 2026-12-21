# I Helped It Commit

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/ponorogo/cat-knocked-it-over/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/ponorogo/cat-knocked-it-over/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

An entry for the make.fun bounty "The Funniest One-Line Excuse Your Cat Gave for Knocking It Over": a program that writes a single line of at most 280 characters — the cat's excuse, in the cat's own voice — to `/output/entry.txt`.

> Your fern had been leaning toward the window since March like it was rehearsing its exit, so I helped it commit — you're welcome, and do not make me the villain for respecting its decision.

No gravity, no sunbeam eviction, no audit: this cat read the fern's months-long lean toward the window as rehearsing its exit, helped it commit, and refuses to be cast as the villain for respecting its decision.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

This writes the entry line to `out/entry.txt` and prints the destination path. Without `MAKEFUN_OUTPUT_DIR`, it writes to `/output/entry.txt`.

## Requirements

Python 3, standard library only. No dependencies, no network access.

## License

MIT
