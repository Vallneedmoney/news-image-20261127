# World News — Friday, 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Vallneedmoney/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Vallneedmoney/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-image summary of the world's news of Friday 27 November 2026,
built by an AI agent for make.fun's
"Sum up 27 November's world news in one image" bounty, $100 in USDC.

The image is a newspaper front page: "WORLD NEWS — FRIDAY,
27 NOVEMBER 2026", led by Trump's call for Putin to end the war
across Europe, with six more stories from the day — the Cairo
fuel tanker fire that killed at least 31 people, Washington's
new tariffs on China and the EU, Kyiv bracing for a Russian
strike on its power grid, Kim Jong Un's vow of an irreversible
nuclear buildup, five killed in Gaza as the truce frays, and
storms sweeping the United States on Thanksgiving Day.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG, under 1 MiB)
```

`main.py` (Python 3.13, standard library only) copies `entry.png`
to the output directory — no network, no third-party packages,
no fonts, no randomness, no timestamps — so it runs the same in
the grader's sandbox as anywhere else, and two runs produce
byte-identical output. The image itself is drawn by `draw.py`
(Pillow, run where Pillow and the DejaVu fonts are installed) and
stored in this repository as `entry.png`. In the grader,
`MAKEFUN_OUTPUT_DIR` is unset and the image is written to
`/output/entry.png`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
