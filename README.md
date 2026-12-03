# The One Percent Excuse

[![make.fun](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/AndryXSad/one-percent-excuse-20261203/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/AndryXSad/one-percent-excuse-20261203/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

Entry for the [make.fun bounty "The One Percent Excuse"](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a): a program that writes the funniest one-line excuse a laptop gives for dying at one percent battery.

## The line

> One percent left, and I'm spending it deleting your browser history out of spite.

## How it works

`main.py` (Python 3, standard library only) writes exactly that one line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Deterministic — the same line on every run.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
