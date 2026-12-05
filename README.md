[![make.fun · u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/inifikry/roast-wifi-makefun/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/inifikry/roast-wifi-makefun/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
# One Line, No Mercy: Roast Your Wi-Fi

Entry for the make.fun bounty
`u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6`.

## What it does

`main.py` writes a single brutal roast line about the entrant's own
Wi-Fi to `/output/entry.txt`. The line is fixed, deterministic, and
written with the Python standard library only: no network, no
external files, no randomness.

## The line

> My Wi-Fi shows full bars and delivers nothing, with the confidence
> of a bouncer who lets everyone in except the internet.

The burn is the most recognisable Wi-Fi betrayal there is: full bars,
zero internet. The bouncer comparison is the surprise turn, and the
sentence is short enough to say in one breath and repeat at dinner.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Gate

`/output/entry.txt` is UTF-8 text, a single line, 1-180 characters,
not only whitespace. `main.py` asserts this before writing.
