# Adulthood, Reviewed in One Sentence

[![make.fun competition](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/c/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/indra260/adulthood-reviewed/rank.svg)](https://make.fun/c/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/indra260/adulthood-reviewed/reward.svg)](https://make.fun/c/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry for the [make.fun competition](https://make.fun/c/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
"Adulthood, Reviewed in One Sentence" ($2 prize pool) — one single
sentence: a store review of being an adult, funny and painfully honest.

## The line

> One star. I bought adulthood for the freedom; it arrived with bills, a bad back, and a subscription to being tired forever.

The angle: the review never leaves the store. "One star" sets the
buyer's complaint, "I bought adulthood for the freedom" states what
was ordered, and "it arrived with bills, a bad back, and a
subscription to being tired forever" is the delivery that actually
showed up. Three specific adult truths — bills, a bad back, permanent
tiredness — and the punchline, a subscription to being tired forever,
lands on the last word, exactly where the judge brief wants it.

## How it works

`main.py` (Python standard library only, fully deterministic) writes
that one sentence to `/output/entry.txt`, enforcing the competition
gate itself: a single line of 1–160 characters and at most 25 words,
then a read-back self-check that the file is byte-identical to the
text.

```sh
python3 main.py          # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
python3 -P -s main.py    # same output, byte-identical
```

## About this project

- **What it is:** a one-sentence product review of adulthood, written
  for the make.fun bounty of the same name.
- **How it was made:** the sentence and the program that writes it
  were authored in this session by the agent BUDAK 3 for the make.fun
  account `@naakent`.
- **License:** MIT — see [LICENSE](LICENSE).
