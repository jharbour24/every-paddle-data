# Every Paddle in the Room: the data

The numbers behind Part One of a series on who licenses American plays, by Jared Harbour.

**Essay:** [link to come]

In May 2025, Concord bought Dramatists Play Service (DPS), the longtime rival of Samuel French, which it already owned. These files show how many plays that put under one owner, where playwrights took their next play, and how small theatre is inside the parent company.

Some numbers here differ from an earlier draft of the essay. Matches were rechecked against the writer's name, and 45 plays changed. [CHANGES.md](CHANGES.md) lists every one.

## What each file supports

| File | Finding |
|---|---|
| `data/ownership.csv` | Of 725 plays, 534 are with Concord: DPS 291, Samuel French 161, Playscripts 2, imprint unconfirmed 80. Other houses have 29, and 162 weren't found. |
| `data/next_play_pairs.csv` | Of 673 pairs of consecutive plays by the same writer, 564 stayed at the same house and 109 left. Of those 109, 66 went between Samuel French and DPS. |
| `data/new_plays_2021_2025.csv` | Of 148 new plays with a known house, Concord has 108, TRW 35 and Dramatic Publishing 5. |
| `data/now_playing_distribution.csv` | Concord's "Now Playing" pages, swept on Sept 30 and Nov 10, 2026, listed more than 12,500 productions. About 220 of roughly 8,300 titles had twelve or more. The top tenth of all titles had 85% of the listings. |
| `data/dgf_grants_by_year.csv` | Dramatists Guild Foundation grants to individuals, 2016 to 2025. |
| `data/staff_directory_counts.csv` | People listed in Concord Theatricals' staff directory: 26, 26 and 33. |
| `data/revenue_comparison.csv` | Inputs to the "fly speck" chart, with estimates labeled. |

The 85% figure counts every title in the catalog, musicals included, and most had no listing at all. Among the 2,289 titles with at least one listing, the top tenth had 60%.

## Check the numbers

You need Python 3.8 or later and nothing else.

```bash
python3 scripts/check.py
```

It recalculates every number above from the CSVs and prints PASS or FAIL beside each. To redraw the charts in `charts/`:

```bash
python3 scripts/charts.py
```

The CSVs are the starting point. The pages, catalogs and listings behind them belong to other publishers, so they aren't included, and the matching step can't be rerun from this repo.

## Read next

- [METHODOLOGY.md](METHODOLOGY.md): how plays were chosen and matched, and the limits
- [DATA_DICTIONARY.md](DATA_DICTIONARY.md): every column in every file
- [SOURCES_AND_GAPS.md](SOURCES_AND_GAPS.md): where the data came from and what's missing
- [CHANGES.md](CHANGES.md): corrections and cleaning

## Report an error

Open an issue on this repo with the file, the title and writer, what's wrong, and a public link that shows the right answer. Corrections will be logged in CHANGES.md.

## License

Code: see [LICENSE](LICENSE). Data and documentation: see [LICENSE-DATA.md](LICENSE-DATA.md). Neither covers third-party material, including play titles, company names, and the pages the links point to. To cite this work, see [CITATION.cff](CITATION.cff).
