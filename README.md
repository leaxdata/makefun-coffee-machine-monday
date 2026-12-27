# makefun-coffee-machine-monday

[![make.fun](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268.svg)](https://make.fun/bounties/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
[![rank](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/leaxdata/makefun-coffee-machine-monday/rank.svg)](https://make.fun/bounties/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/leaderboard)
[![reward](https://make.fun/badge/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/leaxdata/makefun-coffee-machine-monday/reward.svg)](https://make.fun/bounties/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/leaderboard)

A one-line excuse from a coffee machine still carrying Friday's milk
on its steam wand, handing down Monday's first espresso at apology
speed. Entry for the make.fun bounty
[The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday](https://make.fun/bounty/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268)
([leaderboard](https://make.fun/bounties/u-keen-orca-36-4310-the-funniest-one-line-excuse-your-66288268/leaderboard)).

The joke is a sentence, not a breakdown: the neglect is physical and
weekend-long, so the slow drip reads as a punishment the machine is
deliberately handing down on Monday morning.

## Run

```sh
python3 main.py
```

This creates `/output/` if needed and writes the excuse — exactly
119 characters, plus a trailing newline — to `/output/entry.txt`.
An explicit output path may be passed as the first argument, or set
with the `OUTPUT_PATH` environment variable; a blank value falls
back to the default path, and any missing parent directory along
the chosen path is created before writing.
