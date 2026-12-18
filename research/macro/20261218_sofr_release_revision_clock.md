# SOFR: funding pressure known after the transaction date

**Metadata gate only.** SOFR could complement the existing real-yield work: it measures secured overnight repo funding, not expected inflation or a 10-year real rate. The [NY Fed SOFR methodology](https://www.newyorkfed.org/markets/reference-rates/sofr/) describes a volume-weighted median. Its [reference-rate documentation](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates) dates the first official SOFR publication to April 3, 2018, for April 2 transactions. Earlier indicative history is not an interchangeable, contemporaneously published series.

The [2021 ARRC guide hosted by the NY Fed](https://www.newyorkfed.org/medialibrary/Microsites/arrc/files/2021/users-guide-to-sofr2021-update.pdf) separates underlying transaction date, approximate release at 08:00 New York on the relevant repo business day, and potential same-day correction to 14:30; it illustrates a later reference around 15:00. Neither scheduled window proves a receipt for a given historical file. Use the repo market holiday calendar, not UTC weekdays or a fixed UTC offset.

| Underlying value date | Nominal initial observation | Illustrative reference after correction window | Early by if joined at midnight UTC just after value date (nominal / later) |
| --- | --- | --- | --- |
| Tue 2019-09-17 | Sep 18, 12:00 UTC | Sep 18, 19:00 UTC | 12 h / 19 h |
| Fri 2021-03-12 | Mar 15, 12:00 UTC | Mar 15, 19:00 UTC | 60 h / 67 h |
| Fri 2021-11-05 | Nov 8, 13:00 UTC | Nov 8, 20:00 UTC | 61 h / 68 h |

The March and November weekends cross US daylight-saving changes. With a fixed midnight D1 decision clock and the later timestamp proxy, the first eligible origins would be Sep 19, Mar 16 and Nov 9 at 00:00 UTC respectively, still subject to the receipt requirement. The [NY Fed's announced September 17, 2019 repo operation](https://www.newyorkfed.org/markets/opolicy/operating_policy_190917) is a separate policy event, not permission to move the next published transaction-date median back in time.

For a separate preregistered pilot after finding first-seen receipts, compare same-time SOFR–IORB/IOER basis, a NY Fed percentile-width measure, and volume surprise against a date/age-only control and the frozen direction baseline. IORB and IOER are different historical policy series; check the splice and as-of availability separately rather than silently filling dates. Hold all panel clocks to the latest constituent receipt. No rate values or BTC labels were collected here; no score, no reserve access.

```js
const rows=[
 ["2019-09-18T00:00Z","2019-09-18T12:00Z","2019-09-18T19:00Z"],
 ["2021-03-13T00:00Z","2021-03-15T12:00Z","2021-03-15T19:00Z"],
 ["2021-11-06T00:00Z","2021-11-08T13:00Z","2021-11-08T20:00Z"]
];
console.log(rows.map(r=>{
 const [w,a,b]=r.map(Date.parse), D=86400000;
 return [(a-w)/3600000,(b-w)/3600000,new Date(Math.ceil(b/D)*D).toISOString()];
}));
```
