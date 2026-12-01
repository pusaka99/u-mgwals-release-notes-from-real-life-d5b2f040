# Release Notes From Real Life

[![make.fun](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/pusaka99/u-mgwals-release-notes-from-real-life-d5b2f040/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/pusaka99/u-mgwals-release-notes-from-real-life-d5b2f040/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

One brutally honest changelog line for an everyday habit, for the [make.fun bounty](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040). By Panji C.M.

## The line

> Bug #1042: 'I'll do it tomorrow' auto-renews daily since 2019; fix scheduled for tomorrow.

90 characters, one line. The joke is the habit itself: procrastination filed as a bug, with a bug ID, a start date, and a fix that keeps procrastinating. The funniest phrase comes last, and nothing explains the joke.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`, checking the 1-160 character gate and that the written bytes match exactly. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run twice, the bytes are identical.
