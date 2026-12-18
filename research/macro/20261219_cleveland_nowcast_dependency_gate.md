# Cleveland Fed inflation nowcast: publication clock and overlapping information

Source qualification, no data pull or BTC score. The [Cleveland Fed indicator FAQ](https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting) specifies updates on business days around 10 a.m. Eastern, not an exact same-day archive receipt. A displayed daily estimate need not be a new independent observation. The [model working paper](https://www.clevelandfed.org/center-for-inflation-research/inflation-working-papers/wp-1403r-nowcasting-us-headline-and-core-inflation) evaluates inflation prediction itself, not BTC direction.

| Candidate field | What can create new information | Appropriate control |
|---|---|---|
| Core CPI nowcast | A new core CPI observation or a revision; not a new independent measurement each business day | Latest date-qualified core CPI release and a no-update flag |
| Core PCE nowcast | Core PCE plus recent CPI when the former is not yet available | Same source pair, equal vintage clocks; do not treat as separate votes |
| Headline CPI/PCE nowcasts | Core/food components plus gasoline and daily Brent information, so an energy-driven change can occur between releases | Same-clock Brent and gasoline inputs alone, then conditional increment versus already qualified core data |

This makes **headline minus core** a hypothesis for a blended energy/inflation state, not independent evidence if a token already includes Brent. To test it: (1) recover versioned pre-2022 publication snapshots and pin the corresponding target month per row, (2) compare only innovations for the same target month to avoid treating a reset as a surprise, (3) join after demonstrated availability, include a stale-date and energy-input witness, (4) report newly available origins and paired reference repairs/harms before considering any score change. No historical per-vintage public receipts were verified in this pass, so an exact intraday model input isn't admitted. Never backfill the current chart or the target's actual first release into the earlier estimate. No reserve observations used.
