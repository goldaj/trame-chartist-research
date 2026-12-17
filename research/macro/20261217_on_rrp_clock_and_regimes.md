# NY Fed overnight reverse repo: timing and 2021 policy regimes

Do not treat overnight reverse repo (ON RRP) take-up as a single invariant liquidity series. The Fed's standing offer price, per-counterparty limit and eligibility changed in 2021.

| Effective date | Verified change |
|---|---|
| 18 March 2021 | Per-counterparty limit increased from $30bn to $80bn ([NY Fed notice](https://www.newyorkfed.org/markets/opolicy/operating_policy_210317)). |
| 30 April 2021 | NY Fed lowered money-fund eligibility thresholds and removed the separate GSE minimums; eligibility is not the date when a specific added counterparty first participated ([notice](https://www.newyorkfed.org/markets/opolicy/operating_policy_210430), [requirements](https://www.newyorkfed.org/markets/rrp-counterparty-expectations-requirements-2021)). |
| 17 June 2021 | Offering rate moved from zero to 5 bps; the per-counterparty limit remained $80bn ([Fed implementation note](https://www.federalreserve.gov/newsevents/pressreleases/monetary20210616a1.htm)). |
| 23 September 2021 | Per-counterparty limit doubled from $80bn to $160bn ([NY Fed notice](https://www.newyorkfed.org/markets/opolicy/operating_policy_210922)). |

The [2021 operations report](https://resources.newyorkfed.org/medialibrary/media/markets/omo/omo2021-pdf.pdf#page=61) cross-checks the rate/limit regimes. It was retrospective: use the contemporary notices to clock announcements.

The [March 2021 FAQ](https://www.newyorkfed.org/markets/rrp_faq/rrp-faq-archive/rrp-faq-210317) separates the 12:45–13:15 ET operation window from result publication after completion. For regular windows 13:15 is 17:15 UTC when observing daylight time and 18:15 UTC during standard time, **a lower bound on availability**, not a proved historical receipt time. The 31 March 2020 [quarter-end exception](https://www.newyorkfed.org/markets/opolicy/operating_policy_200330) moved start to 12:30 ET but left the close unchanged; do not generalize an exceptional schedule without that day's notice. The current [official API documentation](https://markets.newyorkfed.org/static/docs/markets-api.html) gives historical operation records but does not establish exact historic delivery to a consumer. Do not equate transaction-level retrospective disclosure with same-day aggregate publication.

Potential candidate after qualification: same-operation amount accepted as a surprise versus a trailing release-only baseline, with separate offer-rate and cap states, a quarter-end calendar witness and a weekday/clock-only witness. Non-operation dates are missing, not zero. The change in allowed capacity is not proof of actual counterparty demand or aggregate reserves released. Exact first observable feed timestamps and the pre-2022 archive rows have not been independently recovered here, so no H+1 or J+1 score and no timing claim beyond the source gate. The 2022–26 reserve remains closed.
