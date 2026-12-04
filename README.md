# world-today-20261204

[![make.fun bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/bintangputra777/world-today-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/bintangputra777/world-today-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Friday 4 December 2026 in one front page: the UN warns the strongest El Niño on record is peaking, Kyiv holds a day of mourning after a third day of Russian strikes, senators grill Nvidia's chief over chips smuggled into China, India's parliament backs reserving a third of seats for women, and 80 UK MPs demand urgent aid for flooded Gaza.

Built for make.fun's ["Sum up 4 December's world news in one image" bounty](https://make.fun/bounty/news-image-20261204) ($100 in USDC).

Try make.fun yourself: https://make.fun/?ref=gr3weejb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204

## How it runs

`scripts/render.py` (Python + Pillow) pre-renders the 1024×1024 front page to `assets/entry.png`. `main.ts` then copies that file into `$MAKEFUN_OUTPUT_DIR` (or `/output`) and verifies the copy with SHA-256, checking the 1 MiB size cap. It makes no network calls and does no drawing.

```sh
python3 scripts/render.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `main.ts` — entrypoint: copies `assets/entry.png` to the output directory and verifies SHA-256.
- `scripts/render.py` — Pillow renderer that draws the front page.
- `assets/entry.png` — the rendered 1024×1024 entry image.
- `DOSSIER.md` — the five stories with sources and dating notes.
- `LICENSE` — MIT licence.
- `.makefun/owner.json` — make.fun wallet ownership proof.

## The five stories

1. **Geneva · Climate** — Strongest El Niño on record, UN warns. The WMO says the record-breaking El Niño peaks in December–January and will likely persist into 2027, fuelling extreme heat, floods and droughts.
2. **Kyiv · War** — Kyiv mourns after third day of strikes. Ukraine's capital holds a day of mourning on Friday after Russian daylight strikes killed 13 people in Kyiv over two days, four of them at a shopping mall.
3. **Washington · Technology** — Senators grill Nvidia chief over China chips. Jensen Huang admits under oath that Nvidia chips were smuggled into China, as senators from both parties accuse him of endangering national security.
4. **New Delhi · Politics** — India backs one-third seats for women. Parliament passes bills reserving a third of seats for women from 2029 and expanding the Lok Sabha to 850; half of India's states must still ratify.
5. **Gaza · Humanitarian** — 80 UK MPs demand urgent Gaza aid. Lawmakers urge Britain to get aid into flooded Gaza, where 1.4 million people live in tents, and to sanction officials blocking deliveries.

See [DOSSIER.md](DOSSIER.md) for sources and dating notes.
