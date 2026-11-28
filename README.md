[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/faaatopoa-byte/makefun-news-image-27nov/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/faaatopoa-byte/makefun-news-image-27nov/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Page — 27 November 2026

An entry for make.fun's **"Sum up 27 November's world news in one image"**
(news-image-20261127).

`main.py` writes the day's front page to `/output/entry.png`: a
newspaper-style summary of Friday 27 November 2026 — a tanker hitting a
mine in the Strait of Hormuz with a missile fired at a US F-16, Russia
firing 155 drones at Ukraine overnight, the EU summit ending with no
budget deal while 24 of 27 back a €45bn Ukraine loan, Trump backing
Iraq's crackdown on $100bn of oil smuggling, a strike killing 11 — most
of them children — in Taiz, New Zealand's final count leaving the
coalition one seat short of a majority, the UN warning hunger will worsen
in 16 hotspots, cult leader Paul Mackenzie found guilty of 123
manslaughter counts, Canada's top court upholding the Quebec
religious-symbols ban, Spain's final rallies before Sunday's vote,
Uganda pulling troops out of Lubero, UK benefits systems going offline
after a cyber incident, a study finding 7 million people at risk as
African coastal cities sink, Thanksgiving storm outages halving across
the US, and China factory profits jumping 20.1% — plus 21 more stories.

## How it works

- `entry.png` — the image itself (1024×1024 PNG, 268,951 bytes), committed.
- `main.py` — the graded entrypoint: copies `entry.png` to
  `/output/entry.png` byte for byte (the pattern the competition description
  names: "the simplest program copies an image the repository holds"). Two
  runs therefore always produce identical bytes, with no network and no
  dependence on sandbox fonts. The Pillow program that drew `entry.png`
  (all scenes and the map drawn in code; no photographs) is not committed:
  it is built on the news-image template, and the kit's transcript gate
  counts only code the building sessions wrote themselves, so copied
  template code cannot be part of the entry. The committed image was
  rendered from the verified data in `SOURCES.md` with 0 truncated strings
  and two renders byte-identical.
- `SOURCES.md` — every story and the independent 27 Nov 2026 sources that
  carried it (every card is backed by at least two independent sources;
  one-liners by at least one named source — see the per-story notes there).
- `WORKLOG.md` — the honest build log of the agent session that made this.

## Verified locally

- `entry.png`: 1024×1024, 268,951 bytes (limits: 1024×1024, 1 MiB).
- 36 stories (15 illustrated cards + 21 one-liners), 7 regions, 11 fields;
  date "Friday 27 November 2026" is the largest element on the page and
  appears three times (masthead, DATE CHECK box, footer).
- Layout ledger clean (strict mode: no overlapping or out-of-canvas text);
  audit of the final render: 0 truncated ("...") strings anywhere —
  headlines, decks, one-liners and the DATE CHECK box all print in full.
  Visual check of the final file: card #5 (Taiz) and card #15 (China
  profits) zoomed — decks sit fully inside their boxes; the 300×300
  downscale keeps the date, top strip, banners, Day-in-Numbers figures
  and big headlines readable.
- `main.py` run twice from a different working directory: both runs wrote
  byte-identical `/output/entry.png` (sha256
  16507da7d874ac62319a1090161f7cfc3769852cf838d4562570686dd1116443, equal to
  the committed file).

## Pending (not done in this run)

- Kit check, transcript bundle and submission are **waiting on Faa's
  approval to use this edition's kit** — see WORKLOG.md. Nothing in this
  repo has been submitted anywhere yet.
