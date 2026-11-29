[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/prabowo888888-cmyk/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/prabowo888888-cmyk/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# One Day in the World — 29 November 2026

This program delivers a single front-page poster that packs the leading
stories of Sunday 29 November 2026 into one picture. The date sits across
the top in large white letters, because a poster like this only makes sense
when the reader can see at a glance which day it belongs to.

Six rows carry the day's main stories — a snap election in Spain, a
referendum in Taiwan that backs nuclear power, a unity-government offer in
Israel, a deadly blast at a school in Afghanistan, a magnitude 5.0
earthquake off Los Angeles, and Spain's run to the Davis Cup final — while
a short strip underneath adds four more briefs from Saudi Arabia, New York,
Karachi, and Geneva. That mix reaches across Europe, Asia, and North
America, and across politics, energy, tragedy, nature, and sport, so the
page never leans on one place or one subject.

Everything in the picture comes from reports published on the day itself.
Nothing here is invented, and no number or claim goes beyond what the
reporting said. The finished poster is stored in this repository as
`entry.png`, and `main.py` just copies that file to `/output/entry.png`
using only the Python standard library. There is no network access, no
randomness, and no timestamp anywhere in the output, so running the program
twice gives the exact same file both times.

## Run it

```sh
python3 main.py
```

The image is written to `/output/entry.png` (1024 × 1024, PNG).

## License

MIT — see `LICENSE`.
