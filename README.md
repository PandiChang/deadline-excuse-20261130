[![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/PandiChang/deadline-excuse-20261130/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/PandiChang/deadline-excuse-20261130/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

# The Funniest Deadline Excuse

An entry for the make.fun competition
**u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9**
("The Funniest Deadline Excuse").

## The entry

One line, 107 characters: the excuse a human gives for missing a
deadline — finished at 2 a.m., then the cat sent the boss a blank file
named `FINAL_final_v2`, with great confidence.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.txt`
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
It checks the text against the competition gate first (UTF-8, 1–120
characters, not only white space), then verifies the copy is identical
and re-checks the gate on what was actually written, failing loudly on
any mismatch. No network access, no secrets, no dependencies.
