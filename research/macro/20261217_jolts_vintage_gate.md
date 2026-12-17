# JOLTS: a vintage release, not a month-end observation

## What the archive qualifies

The BLS [national archive](https://www.bls.gov/bls/news-release/jolts.htm) indexes editions by observation month. The [December 2020 edition](https://www.bls.gov/news.release/archives/jolts_02092021.htm) was released on 9 February 2021 at 10:00 a.m. Eastern Time, i.e. 15:00 UTC. The [January 2021 edition](https://www.bls.gov/news.release/archives/jolts_03112021.htm), dated 11 March 2021 at the same local time, explicitly includes its annual benchmarking in that vintage. A timestamp at the end of December, or at 00:00 UTC on the actual release date, would use information early. The archive documents the nominal embargo, not delivery latency to a trading system.

## Matched observations from Table 1

National total openings, seasonally adjusted, in thousands. The columns differ only by the published vintage:

| Observation | 9 Feb 2021 edition | 11 Mar 2021 edition | Revision |
|---|---:|---:|---:|
| September 2020 | 6494 | 6611 | +117 |
| October 2020 | 6632 | 6873 | +241 |
| November 2020 | 6572 | 6766 | +194 |
| December 2020 | 6646 | 6752 | +106 |

The same months differ by 106–241 thousand, and all four selected values differ. This is a deliberately bounded sanity check, not an estimate of revision frequency. Retaining a lag on today's latest series would not recreate the numbers printed in February. Also note that December's preliminary flag in the February release does not apply to the older entries in that same table.

## Admission rule

1. Recover historical releases with source URL, month, nominal embargo in America/New_York, edition/reissue time, national scope and Table 1 column labels.
2. Build an as-of event stream: at release time, update the newly observed month and whichever older observations that edition actually revises. If a reissued value has an uncertain correction clock, keep it unknown until a subsequent documented release or use a conservative upper bound for availability. Do not copy future values into previous rolling baselines.
3. For H+1 admit an event only at the first forecast origin strictly after the documented timestamp (with explicit ingestion buffer); for the daily UTC model carry it forward starting at the next eligible origin. Then compare a release-event-only feature against a correctly lagged level and a release-calendar-only placebo. Do not conflate an observed release with a surprise relative to consensus unless a timestamped contemporaneous consensus source is qualified separately.

Only two historical editions and four overlapping national cells were spot-checked here. No full panel, independent delivery timestamps, or BTC score obtained. Do not select or use the 2022–26 reserve.
