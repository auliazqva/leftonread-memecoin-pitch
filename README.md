# $LEFTONREAD — One-Line Memecoin Pitch

![make.fun bounty](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)
![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/auliazqva/leftonread-memecoin-pitch/rank.svg)
![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/auliazqva/leftonread-memecoin-pitch/reward.svg)

An original one-line memecoin pitch built for the make.fun bounty
[One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45).

**$LEFTONREAD** — the memecoin your ex inspired: no replies, no roadmap, no
utility, just a chart that ghosts you back.

## The pitch

> $LEFTONREAD: the memecoin your ex inspired — no replies, no roadmap, no utility, just a chart that ghosts you back.

One invented coin, one sentence, delivered with a straight face. The name and
the pitch need each other: a coin that leaves you on read, and a chart that
does exactly the same thing back.

## Run it

`main.py` writes the pitch to `entry.txt` in the output directory:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The line is a string constant in `main.py` — nothing is fetched from the
network, and the output is exactly 115 characters of UTF-8 text.

MIT licensed.
