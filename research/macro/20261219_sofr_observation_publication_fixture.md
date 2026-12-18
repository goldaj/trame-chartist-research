# SOFR: effective date is not the public publication date

Fixed historical source fixture, no BTC labels or score. Use the New York Fed [Markets Data API](https://markets.newyorkfed.org/static/docs/markets-api.html) SOFR endpoint on three exact 2019 windows: September 13–23, November 25–December 3 and December 23–31. Require explicit effective dates, numeric rate and schema, uniqueness, weekday/calendar consistency, and report revision flags if actually present. Use the [contemporaneous 2019 SOFR user guide](https://www.newyorkfed.org/medialibrary/Microsites/arrc/files/2019/Users_Guide_to_SOFR.pdf#page=10) for nominal next eligible business day around 08:00 New York and possible approximately 14:30 same-day revision. For release-day inference, pair each effective date only to the next effective business date inside the same sample and flag the last row as boundary without inferring forward. Compare lag against both next UTC date and same-date candidate, with weekend/holiday anomalies and DST in the conversion. Do not equate any nominal times or revision flags with actual historical first-public receipts. No values per case published, no fit, no data dated 2022–26.

## Outcome

Protocol commit `1f6056e0e973cdc03da6ffd3dede1f7c9eaef521`. All three date-bounded NY Fed SOFR requests succeeded: 19 effective-date rows, **16** pairs with the next observed business date, three boundary rows with no inferred later date. Effective dates are unique weekdays, returned revision flags are empty for these rows, and no observed date was outside 2019. Empty flags in the retrospective archive do not certify publication receipts.

| 2019 window | In-sample next-business nominal release lags from effective date midnight UTC | Long-calendar gap cases |
|---|---|---|
| Sep 13–23 | 4 × 36 h, 2 × 84 h | two weekend gaps |
| Nov 25–Dec 3 | 3 × 37 h, 1 × 61 h, 1 × 85 h | Thanksgiving and weekend |
| Dec 23–31 | 3 × 37 h, 1 × 61 h, 1 × 85 h | Christmas and weekend |

A generic next-UTC-midnight join is too early in **16/16** pairs, by **12–61 hours** relative to the nominal 08:00 New York on the observed next business date. In late November and December the UTC clock is **13:00**, unlike **12:00** in September. A date-safe candidate needs a business-day calendar with explicit local hours and actual first-public or revision acknowledgments; falling back after the effective date alone is not safe. This is a fixed fixture for a potential USD liquidity input, not a directional signal.

Reproduce from `https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=YYYY-MM-DD&endDate=YYYY-MM-DD` on those exact dates. SHA-256 in Sep/Nov/Dec order: `33e41660edd7522852980f6e294d5017ed6653522492835aa690ba426f61f177`, `420e898d32914178c257dc30f8dbd4c91aaab3a798f78a392a18ad5b5c3648ab`, `ea5158b2e3b34c508ba93cb3c11a599af5f0dac71fec1ea38235c0b9c8159e31`. No raw values distributed or reserve accessed.
