# The World in One Picture — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/yiw8551/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/yiw8551/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206)
($100, top 50 paid; entries close 8 December 2026, 08:00 CST).

One image sums up Sunday 6 December 2026: **36 verified stories across
9 regions and 5 continents** — Ukraine hits a Russian fuel plant, Gaza
braces for a new storm, Gambia counts a tight vote, Canada takes the
CONCACAF women's crown, Gukesh must win Game 10, and a record 19 million
players log on for Drake's Fortnite concert.
Layout follows the newspaper front-page pattern: masthead and lede, a
six-part timeline, a six-number strip, 13 numbered scene cards (3 big with
"Why it matters"), a world map with matching numbered pins, 23 further
briefs with sources, and honest DATE CHECK and HOW SURE boxes.

## How it works

`render.py` (pure Python standard library, no PIL) draws the page with a
5x7 bitmap font defined in code, hand-drawn scenes and a coarse world map,
and writes `entry.png` (1024x1024). `main.py` copies that image to the
output directory. Both runs write byte-identical output.

```sh
python3 render.py   # writes entry.png
python3 main.py /output
```

## Verification

Every story was checked against at least one named reputable source on
6 December 2026; the verified list is in the build notes. Stories from
other dates are flagged in the image's DATE CHECK box, never passed off
as 6 December news. All scenes are hand-drawn, not photographs.

## License

MIT — see LICENSE.
