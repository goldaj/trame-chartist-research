# Federal Reserve FOMC: release clock qualification pilot

Do not assign a generic 14:00 New York time to every statement. The [2013 Board rule](https://www.federalreserve.gov/newsevents/pressreleases/monetary20130313a.htm) specifies regularly scheduled meetings, not emergency decisions.

| Material | Local labeled release | UTC | Evidence |
|--|--|--|--|
| 2020-03-03 emergency statement | 10:00 EST | 15:00Z | [Statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm) |
| 2020-03-15 emergency statement, Sunday | 17:00 EDT | 21:00Z | [Statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm) |
| 2021-12-15 economic projections | 14:00 EST | 19:00Z | [Release wrapper](https://www.federalreserve.gov/newsevents/pressreleases/monetary20211215b.htm), corroborated by the [meeting index](https://www.federalreserve.gov/monetarypolicy/fomcpresconf20211215.htm) and the [statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20211215a.htm) |

**Clock anomaly:** the [accessible December 2021 projection payload](https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20211215.htm) says EDT. December 15 had standard time in New York, and the release wrapper explicitly says EST, so parsing the payload's abbreviation literally backdates the public release by one hour. Retain the discrepancy in provenance; use the wrapper/index time, not the inner display label. Nominal published timestamps are not audit logs of individual receipt.

The 14:00 New York default would make the March 3 release four hours late and the March 15 Sunday release three hours early. For a retrospective BTC event study, using the corrected nominal timestamps cannot justify reading a central-bank statement before publication. Require event-specific sources, split scheduled versus emergency events, use the next completed bar as the first conservative feature cutoff, and choose same-weekday/time comparisons. The small pilot has no market score and does not qualify a forecast or a calibrated policy surprise.
