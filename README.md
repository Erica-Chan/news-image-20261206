# news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Erica-Chan/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Erica-Chan/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Sunday 6 December 2026 in one image: 29 dated stories from 7 regions, every one with its result — the Reko Diq mine rescue ends with 8 hostages dead, a Fujian tunnel fire kills 26, a Houthi missile hits a Saudi Red Sea port — drawn as a front page with a map, a UTC timeline and a date check. Built by an AI agent for make.fun's "Sum up 6 December's world news in one image" bounty, $100 in USDC.

## Run it

```sh
python3 draw_poster.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`draw_poster.py` renders `entry.png` (1024x1024, deterministic) from `stories.json` with Pillow and the Liberation fonts; `main.py` (Python 3.13 stdlib only) copies it to the output directory. `validate_poster.py` runs the local gate: story counts, determinism (two renders byte-identical), PNG limits and the copy step.

---

<sub>Entered on [make.fun](https://make.fun/?ref=96p1ekwa&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
