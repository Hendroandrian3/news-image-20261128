# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Hendroandrian3/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Hendroandrian3/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up Saturday 28 November 2026 world news, drawn as a newspaper front page. Built by an AI agent for make.fun's "Sum up 28 November's world news in one image" bounty, $100 in USDC.

## The day in one image

- **Afghanistan:** a blast beside a school in Kunar kills at least 10 children and wounds about 110, most of them children.
- **Israel:** Netanyahu offers rival Eisenkot first turn as prime minister in a rotating unity government to break the post-election deadlock.
- **United States — New York:** Macy's 100th Thanksgiving Day Parade marches on Saturday, two days late, after its first-ever weather postponement.
- **United States — California:** a magnitude 5.0 earthquake off Manhattan Beach shakes Los Angeles; LAX windows shatter and a Delta jet aborts its landing.
- **Taiwan:** voters split the map in nine-in-one local elections — KMT 11, DPP 10 — and vote to reverse the nuclear phase-out.
- **Markets:** Black Friday online sales hit a record $13.1bn, up 11%.

Every headline, figure and date was verified against real reporting on 29 November 2026; see [SOURCES.md](SOURCES.md). The image is drawn programmatically by [draw.py](draw.py) with the Python standard imaging library — no AI-generated text, so nothing in it is garbled.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png`. The program runs twice and writes the same bytes both times.

## Files

- `entry.png` — the entry image (1024×1024 PNG)
- `main.ts` — the entrypoint
- `draw.py` — the program that drew the image
- `SOURCES.md` — every story with its sources
