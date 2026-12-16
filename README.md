# Funniest 2030 Prediction

![make.fun bounty](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)
![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/rayarvan77/funniest-2030-prediction-52acb5/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/rayarvan77/funniest-2030-prediction-52acb5/reward.svg)

An entry for [The Funniest 2030 Prediction in One Line on make.fun](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1).

## The idea in the cup

Cafes are already halfway to automation: apps remember the drink,
machines time the shot, and a screen calls out a name that may or
may not belong to anyone standing nearby. By 2030 a robot barista
pouring a perfect oat-milk coffee in forty seconds feels less like
science fiction and more like a Tuesday.

The stubborn part is the name. Handwriting may disappear, but the
proudly wrong cup label is a ritual no upgrade should take away.
That small, warm failure is the twist: the future arrives on time,
with exactly the right drink, addressed to somebody almost you.

## What the program does

- `main.py` holds one prediction and nothing else up its sleeve.
- A guard counts the finished line against the 160-character cap.
- The same guard rejects line breaks, keeping the entry one line.
- The line is written as UTF-8 text to `/output/entry.txt`.
- It is also printed, so a local run shows precisely what was sent.
- No network, no randomness, and no third-party packages are used.
- Python 3.13 standard library is the whole ingredient list.

## Running it locally

Point `ENTRY_OUTPUT` at a scratch file when trying it at home:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 -P -s main.py
wc -m /tmp/entry.txt
```

Without that variable, the program writes to `/output/entry.txt`,
which is where the make.fun grader collects the judged text.

## Why this line

- It names a year, a place, a drink, and a time: concrete details
  are easier to picture than a grand claim about "the future".
- Both halves are plausible on their own, so the laugh comes from
  their collision rather than from an impossible gadget.
- The humour is gentle and family-safe; nobody is the butt of it
  except a cup label, and cup labels have broad shoulders.
- It reads aloud in one breath, with the turn saved for the end.
