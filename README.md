[![make.fun · u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/huahhhas/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/huahhhas/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

# A Dog's One-Line Yelp Review

Entry for the make.fun bounty `u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9`.

`main.py` writes a single line to `/output/entry.txt`: a dog's one-star Yelp review of the vacuum cleaner — the loud crumb-thief that never plays fetch. The dog escalates the only way a dog can: by reporting it to the mailman. The mailman ignores him too.

The review is one line, 1–200 UTF-8 characters, with the star rating baked into the joke. `main.py` self-checks the length and single-line rule before writing.

## The entry

> The vacuum: 1/5 stars. It steals my crumbs, screams at nothing, and has never once played fetch. I reported it to the mailman. He ignored me too.

Why it works: pure dog logic drives the verdict (crumbs, noise, fetch), the 1/5 stars are the joke's verdict, and the punchline re-reads the whole review — the dog's only authority figure is the mailman, and even he won't help.

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT` to choose the output path (default `/output/entry.txt`).
