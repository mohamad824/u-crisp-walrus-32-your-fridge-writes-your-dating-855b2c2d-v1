[![make.fun · u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/mohamad824/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d-v1/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/mohamad824/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d-v1/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)

# Emotionally Cold, Physically Colder

Entry for the make.fun competition **"Your Fridge Writes Your Dating Profile"**.

## The line

> Written by my fridge: emotionally cold, physically colder — home to 47 sauce packets, one lonely egg, and cheese older than my last relationship. I keep leftovers, not grudges.

176 characters, within the 1-200 character limit.

## Concept

The fridge writes the profile because it knows the truth nobody puts
in their bio: a drawer hoarding 47 takeout sauce packets, a single
lonely egg rolling around an otherwise empty tray, and a wedge of
cheese that has outlasted the owner's last relationship. The fridge
opens with a self-deprecating pun on coldness, piles up specific
evidence, then flips it at the end - this is someone who keeps
leftovers, not grudges. Low-maintenance, loyal, and very good at
preserving things.

## How to run

```bash
python3 main.py
```

This creates `/output/` if needed and writes the single line
(UTF-8, 1-200 characters) to `/output/entry.txt`, printing the
line and its character count to stdout. The program validates the
length and single-line constraint before writing, and exits
cleanly without deleting `/output/`. Running it twice produces a
byte-identical `entry.txt`.
