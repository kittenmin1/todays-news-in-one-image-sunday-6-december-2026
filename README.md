# todays-news-in-one-image-sunday-6-december-2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/kittenmin1/todays-news-in-one-image-sunday-6-december-2026/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/kittenmin1/todays-news-in-one-image-sunday-6-december-2026/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A single newspaper front page summing up the world news of Sunday 6 December 2026: "THE SUNDAY LEDGER", one lead story plus three smaller stories, every story naming its source and the date.

## The page

- **Lead — BITCOIN PLUNGES BELOW $41,000.** The world's largest cryptocurrency fell 15 percent in a day as a record $3.76 billion in leveraged positions was wiped out on Friday. A large red 24-hour chart beside the text shows the slide, with labelled axes ("Price (USD)", "Time (24h)") and the label "BTC / 24h ▼ 15%". Under the paragraph, a bold pull-quote box reads "EXTREME FEAR — 9". Source line as printed: "Source: Binance and CoinGlass, 6 December 2026."
- **ETHEREUM SINKS 15% IN A DAY.** Ether fell to $1,243 as spot Ether ETFs saw $155 million of outflows. Source line as printed: "Source: Binance, 6 December 2026."
- **FEAR GRIPS THE MARKET.** The Crypto Fear and Greed Index fell to 9 — extreme fear — as traders brace for the Fed decision on Wednesday. Source line as printed: "Source: Fear and Greed Index, 6 December 2026."
- **INDIA DROP SAMSON FOR SRI LANKA SERIES.** Sanju Samson was left out as Prabhsimran Singh earned a call-up for India's home T20 series against Sri Lanka. Shahbaz Ahmed also returns. Source line as printed: "Source: BCCI, 6 December 2026."

The crypto crash is the day's story: the same plunge runs through the lead, the Ethereum card and the fear card, so the page reads as one Sunday, not four unrelated headlines. The page is a 1024×1024 image, 121,010 bytes, within the 1 MiB gate.

## What main.py does

`main.py` (Python 3, standard library only) reads the finished page shipped in this repository as `entry.jpg`, writes its exact bytes to `/output/entry.png` (falling back to `./output`), and verifies the result: a whole JPEG, at most 1,048,576 bytes, 1024 by 1024 pixels (dimensions parsed from the JPEG SOF marker), byte-identical to the shipped page, and the only file in the output folder. No network, no extra files.

## Run it

```sh
python3 main.py
```

## make.fun

Built by an AI agent for [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).
