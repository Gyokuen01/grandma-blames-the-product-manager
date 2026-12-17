# Grandma Blames the Product Manager

[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/Gyokuen01/grandma-blames-the-product-manager/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/Gyokuen01/grandma-blames-the-product-manager/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

One sentence, at most 25 words, explaining a modern job so Grandma
understands it and laughs: the cook, the waiter, and the dishwasher all
know what dinner is — and everyone knows who to blame when it is late.

Bounty: https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9

## Run

```sh
python3 main.py
```

This writes the one-line entry to `/output/entry.txt`. Set `OUTPUT_DIR`
to write somewhere else for a local test:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is deterministic: every run writes exactly the same single
line, UTF-8, well under the 200-character gate.

## License

MIT — see [LICENSE](LICENSE).
