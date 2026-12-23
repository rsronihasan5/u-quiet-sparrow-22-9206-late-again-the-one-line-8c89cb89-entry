# Lost Ten Minutes to Panicking — Late Excuse

![Bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)
![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rsronihasan5/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89-entry/rank.svg)
![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rsronihasan5/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89-entry/reward.svg)

Entry for the make.fun bounty
[Late Again: The One-Line Excuse Contest](https://make.fun/competitions/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89).

`main.py` (Python standard library only) writes one line to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, falling back
to `/output`):

> Sorry I'm late — I checked the time, panicked, and somehow lost ten
> minutes to the panicking itself.

100 characters, inside the 1–160 character gate. Ten candidates were
written and strict-judged against the published criteria in
`CANDIDATES.md`; only the strongest is submitted.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Verification

- Fresh output directory: exit 0.
- Populated output directory (stale `entry.txt` plus an unrelated
  file): exit 0, stale entry overwritten, unrelated file preserved,
  output directory itself never removed.
- As uid 65534, fresh and populated: exit 0, byte-identical output.
