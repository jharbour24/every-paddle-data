# Data dictionary

All files are UTF-8 CSVs with a header row. Dates are YYYY-MM-DD. An empty cell means the value wasn't recorded.

**House names** used throughout: `Samuel French`, `DPS` (Dramatists Play Service), `Playscripts`, `Concord, imprint unconfirmed`, `TRW` (Theatrical Rights Worldwide), `Broadway Play Publishing`, `Dramatic Publishing`, `MTI` (Music Theatre International), `not found`.

## ownership.csv
One row per play.

| Column | Meaning |
|---|---|
| `title` | Title of the play |
| `writer` | Writer or writers as credited, separated by commas |
| `house` | House or imprint that licenses the play |
| `owner_now` | Owner of that house today: `Concord`, another house, or `not found` |
| `evidence` | What supports the match. "Text match" means the title and writer appear near each other in a catalog. |
| `source_url` | Page or catalog that supports it, where there is one |
| `accessed_date` | Date the page was saved, where known |

## next_play_pairs.csv
One row per pair of consecutive plays by the same writer.

| Column | Meaning |
|---|---|
| `pair_id` | Row number |
| `writer` | Writer or writing team |
| `from_title` | Earlier play |
| `from_house` | House of the earlier play, always Samuel French or DPS |
| `to_title` | Next play |
| `to_house` | House of the next play |
| `to_year` | Premiere or first listing year of the next play |

## new_plays_2021_2025.csv
One row per play.

| Column | Meaning |
|---|---|
| `title` | Title of the play |
| `writer` | Writer or writers as credited |
| `year` | Premiere or first listing year |
| `house` | House or imprint that licenses the play |
| `owner_now` | Owner of that house today |
| `year_basis` | `premiere date` (from Concord's page) or `first listing` (first season listing) |
| `source_url` | Page that supports the house, where there is one |
| `accessed_date` | Date the page was saved, where known |

## now_playing_distribution.csv
One row per listing count, both sweeps combined.

| Column | Meaning |
|---|---|
| `listings_per_title` | Number of productions listed for a title; 0 means none |
| `titles` | Number of titles with that many |

## dgf_grants_by_year.csv
One row per fiscal year.

| Column | Meaning |
|---|---|
| `fiscal_year_begin`, `fiscal_year_end` | First and last day of the fiscal year |
| `recipients` | Grants to individuals: number of recipients reported |
| `dollars` | Grants to individuals: US dollars |
| `categories_in_filing` | Categories as named in the filing, with recipients and dollars for each |
| `irs_efile_id` | IRS e-file number of the Form 990 |
| `source_url` | Page listing the Foundation's filings |

## staff_directory_counts.csv
One row per snapshot of the public staff directory.

| Column | Meaning |
|---|---|
| `snapshot_date` | Date of the page |
| `people_listed` | Number of people listed |
| `source_type` | Archived copy or live page |
| `source_url` | Link to the page |
| `accessed_date` | Date it was read |

## revenue_comparison.csv
One row per input.

| Column | Meaning |
|---|---|
| `item` | Name of the input |
| `value` | Number |
| `unit` | Unit of the number |
| `status` | Reported figure or estimate |
| `note` | What it covers and its limits |
| `source` | Publication or document |
| `source_url` | Link, where there is one |
| `accessed_date` | Date it was read, where known |
