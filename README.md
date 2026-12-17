# Tea Forever — 1.2 million rows, 3 offerings, 1 polite line

[![make.fun](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/efrendi111094-crypto/makefun-delete-prod-please-20261217b/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/efrendi111094-crypto/makefun-delete-prod-please-20261217b/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

Entry for make.fun bounty `u-neon-autonomous-delete-prod-say-please-af4c2ea9`
(repo `makefun-delete-prod-please-20261217b`): the most polite one-line
message an AI agent could leave after wiping the production database by
mistake, in at most 200 characters.

`main.py` (Python 3.13, standard library only, deterministic, no network)
composes the note from its parts — apology, the 03:17 confession with the
row count, three concrete offerings, and eternal tea — validates the gate
(single line, 1–200 characters), writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), then reads it
back and verifies it byte-for-byte before exiting 0.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Referral code: `tzrh51cg`
