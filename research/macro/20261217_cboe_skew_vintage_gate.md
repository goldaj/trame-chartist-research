# Cboe SKEW: methodology vintage gate

SKEW could measure the shape of the S&P 500 option-implied distribution rather than its scale (VIX), but an ordinary lag will not protect a backtest from a rewritten index history.

- The [2011 Cboe white paper](https://cdn.cboe.com/resources/indices/documents/SKEWwhitepaperjan2011.pdf#page=5) defines SKEW from the price of a skewness payoff and applies an affine transformation. This is the relevant historical definition when reading contemporaneous publications.
- The [July 2025 consultation result](https://cdn.cboe.com/resources/release_notes/2025/Consultation-Results-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-SKEW-.pdf#page=1) says changes were considered appropriate but leaves the method and date to a later notice.
- The [October 2026 second consultation](https://cdn.cboe.com/resources/release_notes/2026/Consultation-Regarding-Proposed-Changes-to-the-Cboe-SKEW-Index-Part-2.pdf#page=1) proposes a new method and a revision of historical observations from January 22, 2013, unlike the old archive beginning in 1990. It is a proposal, not proof of implementation; no final implementation notice was verified in this source check.

Before using a score, preserve an independently dated pre-change close archive or verify which method generated the precise history file, then compare a predeclared date sample against contemporaneous publisher material. Check the first observation as a screen, not proof that all later values are untouched, and record file fingerprint and exact version. Never splice old and new definitions under the same token. A recalculated post-2013 series is not the primary point-in-time input. No SKEW score, no reserve access.
