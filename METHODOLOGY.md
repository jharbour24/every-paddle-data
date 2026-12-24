# Methodology

## Ownership: 725 plays

**Which plays.** A play is included if it did at least one of these:

- opened on Broadway in an original production
- had its first season listing, in *American Theatre*'s listings, at one of 12 Off-Broadway companies: the Public, Signature, Playwrights Horizons, Atlantic, Manhattan Theatre Club, Lincoln Center Theater, New York Theatre Workshop, Roundabout, Vineyard, Second Stage, Soho Rep or MCC
- appeared on an *American Theatre* most-produced list

The listings begin with the 2010-11 season. Musicals, duplicates and entries that aren't play titles were removed. Each play counts once, whatever its number of productions.

**Which house.** Titles were matched to licensing houses' pages and catalogs, then checked against the writer's name. Where the only page for a title named a different writer, the play is marked "not found." `ownership.csv` shows the evidence for each match.

**Who owns it.** Samuel French, DPS and Playscripts all belong to Concord. `owner_now` groups them.

## Next play: 673 pairs

Each writer's plays with a known house were put in order of year. Each play and the next one make a pair. A pair counts if the first play was at Samuel French or DPS. "Stayed" means both plays are at the same house. "Left" means they aren't. Writers with several plays appear in several pairs. Many writers who had died were taken out, because they can't choose a house for a next play.

## Newest plays: 148

Plays dated 2021 to 2025 for which a licensing house was found. The year is the premiere date on Concord's page or, failing that, the first season listing. `year_basis` says which.

## Now Playing

Concord's public "Now Playing" pages were read on Sept 30 and Nov 10, 2026. Listings with the same title, organization, city and start date were counted once. The list of titles comes from archived addresses of Concord catalog pages, plus listed titles not among them. Only the number of titles at each count is published, because the full list would be close to a copy of Concord's.

## Grants

Recipients and dollars come from Schedule I of the Foundation's Forms 990. They cover all grants to individuals, not only emergency grants. Most filings don't separate the two.

## The fly speck

Concord doesn't publish theatre revenue. The estimate adds two numbers:

- **$100 million:** theatre licensing before the 2025 purchase, from Forbes in 2021. Forbes gave no source.
- **$35 million:** the sale price of the Broadway Licensing business, DPS included, as alleged in a lawsuit. It stands in for one year of revenue and assumes the business sold for at least that much.

The $135 million total is an estimate, not a reported figure. It includes musicals, so plays alone are smaller.

## Limits

- **80 Concord plays have no confirmed imprint.** They are counted as Concord's but not as Samuel French or DPS.
- **Plays in DPS catalogs from 2005 to 2021 are assumed to be with Concord now.** Some may have left since.
- **The premiere or listing year stands in for the signing date.** Contract dates aren't public, so the order of plays may not be the order of deals.
- **Most new plays had no house we could find.** The 148 are the ones that did, so their shares don't describe all new plays.
- **A production listing isn't a license or a royalty.** Now Playing counts show what Concord listed, not what anyone was paid.
- **Some matches rest on weaker evidence.** Rows marked "text match" were found by the title and writer appearing near each other in a catalog. Rows marked "earlier match; writer not rechecked" weren't confirmed a second time. A few corrections rely on Concord's UK pages, which may not reflect US rights.
- **Some pairs may be missing.** When corrections moved a play to Samuel French or DPS, a later play by that writer may not be in the source table, so a pair starting there can't be added.
- **Classics are hard to match.** Plays by Shakespeare, Chekhov or Ibsen exist in many versions. Most are "not found" unless a version could be identified.
- **Two sweeps aren't a year.** Now Playing covers what was listed on two dates.
