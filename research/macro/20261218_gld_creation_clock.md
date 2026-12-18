# GLD primary-market flow: three clocks that must not be mixed

**18 December 2026 — source gate only. No observations, fitted parameters or BTC scores. The 2022–2026 reserve was not accessed.**

The [2021 trust report, pp. 8–10](https://www.spdrgoldshares.com/media/GLD/file/SPDR_Gold_Trust_Form_10K_Q4-2021.pdf#page=12) distinguishes an authorized participant's order from subsequent settlement. Orders are due by the earlier of 16:00 New York and the exchange close. The report describes ordinary creation gold allocation and redemption delivery on the second business day following the order, with redemption exceptions. A dated holdings or issued-share change therefore cannot be assumed to have been known on the inferred order date. Do **not** move the signal two days backward.

The [issuer's quote and holdings page](https://www.spdrgoldshares.com/usa/gld/) currently describes two New York update windows for outstanding shares (10:30–10:45 and 16:00–16:45), while the close-time bid/ask midpoint and daily volume are updated in an evening window (21:30–22:30). The NAV fixing is a separate clock. These are advertised field schedules, not timestamped receipts or evidence that the same hours applied in 2017–2021. An end-of-day row has no established receipt for either field here; do not infer it from the date or from a different field.

| Illustrative session | End of second outstanding-share window (UTC) | End of evening midpoint/volume window (UTC) |
|---|---:|---:|
| 2021-03-12 | 21:45 | 2021-03-13 03:30 |
| 2021-03-19 | 20:45 | 2021-03-20 02:30 |
| 2021-11-05 | 20:45 | 2021-11-06 02:30 |
| 2021-11-12 | 21:45 | 2021-11-13 03:30 |

Reproduce the calendar table using Python 3 with IANA timezone data: for each session date, combine it with local times 16:45 and 22:30 and `tzinfo=zoneinfo.ZoneInfo("America/New_York")`, then use `.astimezone(datetime.timezone.utc)`. Under the current advertised windows, assigning evening fields to the following midnight UTC could place them 2.5–3.5 hours too early, even though the same day's outstanding shares have a different nominal update window.

**Admit only after provenance passes.** Seek timestamped contemporaneous sponsor snapshots, preserve their versions, and keep holdings, outstanding shares and premium/discount on separate earliest-observed timestamps. Once qualified, pre-register one matched-origin BTC comparison: add `(shares_t - shares_last_release) / shares_last_release` at receipt, using the last released value, explicit age and market-closure indicators; compare with price-only GLD, age-only, and a one-week delayed share series. Test whether creations/redemptions add information beyond gold returns, not whether the gold ETF follows gold. Do not equate settlement, flows in dollars, investor intent or a verified causal gain. No candidate promotion from this source gate.
