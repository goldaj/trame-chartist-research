# BEA GDP vintage clock: the 2018Q4 shutdown exception

**Scope:** bounded source-availability check, not a directional backtest. The fixture uses dates and release labels only; it uses no GDP values, market data, or 2022–2026 holdout. The test was fixed before running: take the originally intended day, the actual initial and third releases, the next quarter's normal advance release, and compute the first UTC H1/D1 origin at or after their documented embargo times. A canceled release never emits a token.

| Quarter and vintage | Eastern release metadata | UTC floor on availability | First whole H1 origin | First D1 UTC origin |
| --- | --- | --- | --- | --- |
| 2018Q4 originally planned advance | Jan 30, 2019; canceled | — | — | — |
| 2018Q4 initial | Feb 28, 2019, 08:30 EST | Feb 28, 13:30 | Feb 28, 14:00 | Mar 1, 00:00 |
| 2018Q4 third | Mar 28, 2019, 08:30 EDT | Mar 28, 12:30 | Mar 28, 13:00 | Mar 29, 00:00 |
| 2019Q1 advance | Apr 26, 2019, 08:30 EDT | Apr 26, 12:30 | Apr 26, 13:00 | Apr 27, 00:00 |

The [BEA initial release](https://www.bea.gov/news/2019/initial-gross-domestic-product-4th-quarter-and-annual-2018) explicitly replaces both originally scheduled advance and second releases. Its [February notice](https://www.bea.gov/news/blog/2019-02-06/new-dates-set-gdp-personal-income-and-international-trade) explains that some, not all, inputs normally available for the second estimate were included. The [March third release](https://www.bea.gov/news/2019/gross-domestic-product-4th-quarter-and-annual-2018-third-estimate-corporate-profits-4th) and [April advance release](https://www.bea.gov/news/2019/gross-domestic-product-1st-quarter-2019-advance-estimate) provide the next embargo headers.

If January 30 were assigned a conventional 08:30 EST and the February vintage backdated to that fictional observation, the feature would be prematurely available on **696 hourly or 29 daily UTC origins**. Those are grid sizes, not counts of decisions changed. The March clock also shows why a fixed UTC−5 offset is wrong. Treat the scheduled embargo as a **lower bound**, not evidence of exact historical file access. Key the token by quarter plus actual issuance and retain the publisher's stage label; do not manufacture a separate February second release or infer a revision by comparing duplicate January/February copies. A future test would need archived vintages and an explicit conservative rule for delivery latency, and would compare timestamp-aware and intentionally stale features on equal origins. No directional score was computed.

## Reproduce the metadata fixture

Run with a standard JavaScript runtime. The Jan 30 time below is a deliberately fictitious negative control, not an asserted historical publication.

```js
const [planned, init, third, next] = [
  "2019-01-30T13:30:00Z", "2019-02-28T13:30:00Z",
  "2019-03-28T12:30:00Z", "2019-04-26T12:30:00Z"
].map(Date.parse);
const h = 3_600_000, d = 24 * h;
const first = (t, unit) => Math.ceil(t / unit) * unit;
console.log([h, d].map(unit => (first(init, unit) - first(planned, unit)) / unit));
for (const t of [init, third, next]) {
  console.log([h, d].map(unit => new Date(first(t, unit)).toISOString()));
}
```
