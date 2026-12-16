# NY Fed repo operations: information clock before testing

**Source audit only, 16 December 2026.** No market samples, no backtest, no change to CUT/TWIN or to the closed 2022–2026 reserve.

## A witnessed failure of the scheduled timestamp

| 17 September 2019, New York | UTC (EDT = UTC−4) | What it establishes |
|---|---:|---|
| 09:10 announcement | 13:10 | The Desk announced an overnight operation with a $75bn cap; timing described retrospectively in the [FOMC transcript](https://www.federalreserve.gov/monetarypolicy/files/FOMC20190918meeting.pdf#page=83). |
| 09:30–09:45 initially scheduled | 13:30–13:45 | The planned auction window, not execution or result publication. |
| 09:55–10:10 rescheduled | 13:55–14:10 | The [Desk notice](https://www.newyorkfed.org/markets/opolicy/operating_policy_190917) records a technical delay. The revised close is a lower bound, not a result timestamp. |

For a UTC-hour grid, joining auction results at 14:00 based on the planned 13:45 close is at least ten minutes premature. A 15:00 join is the first hour not ruled out by the revised close alone; it is **not** proven permissible without a publication record. The notice for the [next day's operation](https://www.newyorkfed.org/markets/opolicy/operating_policy_190917a) gives 08:15–08:30 ET for September 18. The [NY Fed staff report](https://www.newyorkfed.org/research/staff_reports/sr918) distinguishes its previous-afternoon announcement from the actual auction.

## Candidate signals and eligibility

- **Announcement:** previously known auction window, cap and terms. May enter only after the announcement vintage is attested, including any reschedule. Cap is not award size.
- **Outcome:** requested/awarded, award/cap and awarded collateral mix, joined only after the first summary release is attested. The [2019 Desk FAQ](https://www.newyorkfed.org/markets/repo-agreement-ops-faq-191011.html) distinguishes the post-operation summary from dealer-level data published two years after the quarter. A timestamp field for operation end is not a substitute for public receipt.
- **Controls:** compare announcement-only vs outcome vs delayed outcome on identical origins and the same CUT/TWIN decisions. Day/holiday and emergency-window controls must separate pre-announced routine days from this outlier. Separate overnight/term, repo/reverse repo, tests and genuine operations, and regimes before/after July 2021 using the [official parameters archive](https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/repo-reverse-repo-agreements/repurchase-agreement-operational-details). No treating a missing row as a zero award. Normalisation must use actual caps with original vintage, not future-known ceilings.

Before any trading-direction test, fix cohorts and controls and locate a historical original-results timestamp field or archive. If only publication day can be established, exclude intraday joins; consider only a conservatively delayed daily arm after the full US date. If publication day itself can't be established, report coverage only. No predictive conclusion comes from the example.

## A second failure mode: revised terms, not just revised clocks

The [NY Fed schedule archive](https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/repo-reverse-repo-agreements/repurchase-agreement-operational-details) explicitly dates two changes: on 25 November 2019 it raised the published minimum size of the 2 December 42-day operation from $15bn to $25bn; on 2 December it made the same change for the 9 December 28-day operation. The final calendar alone overstates the then-known floor by 66.7% if projected back before either amendment. Do not equate an advertised minimum sized operation ("at least") with the actual ceiling. A floor surprise is a distinct event, and a bid-to-cap ratio is eligible only with an exact cap, not by substituting the announced floor.

The same archive gives different scheduled clocks within January 2021: 13:30–13:45 ET for overnight vs 08:15–08:30 ET for the term events. These differ by 5h15 on the same calendar dates. Keep one row per operation and term, join the last attested vintage for that op only, and use the scheduled clock only for announcement features, never the first print. Jan 19 is an example of coexisting overnight and term entries, not evidence of when either result was published. No new BTC score.
