# news-image-20261205 — The World in One Page

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/sbx20100804/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/sbx20100804/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper-style front page summing up Saturday 5 December 2026 in a
single 1024×1024 image: **"THE WORLD IN ONE PAGE"**.

Six stories from the day, across regions and beats:

1. **Russia** — a blast kills five at the Sarov nuclear research centre
2. **Indonesia** — 62 killed as unrest over self-rule flares in Papua
3. **North Korea / China** — Kim Jong Un ends his first state visit to China
4. **Gaza** — winter floods swamp displacement camps
5. **Climate** — the record El Niño is set to last into 2027
6. **India** — the central bank lifts its key rate to 6%

Each story gets a headline, a short factual summary and a small drawn
icon. The image is rendered with Pillow by `draw_news.py`; see
`STORIES.md` for the source of every story.

## Run it

```sh
python3 main.py
```

`main.py` (standard library only) copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), sets mode 0644,
verifies the copy's sha256 matches the committed file, and prints the
output path and hash.

To redraw the image from scratch:

```sh
python3 draw_news.py
```

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)</sub>
