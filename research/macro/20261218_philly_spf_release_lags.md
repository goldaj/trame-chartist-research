# Philadelphia Fed SPF: date gate for a survey-state token

This checks official timing metadata, not asset predictions. Freeze: all 20 quarterly dates in 2017–21, split 2017–19 / 2020–21 exactly as the BTC research windows. The comparison is publication date versus deadline plus three **calendar** days; no forecast values, labels, score, or holdout data enter the test.

The [Philadelphia Fed historical date file](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/spf-release-dates.txt) separates the response deadline from the public news release. The [survey FAQ](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/spf-faqs) describes a roughly three-day interval and notes individual projection timestamps are not recorded. The [2021Q4 dated release](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/spf-q4-2021) independently agrees with the archive for that wave.

| Cohort | Lag range / median (calendar days) | Deadline + 3 is early / equal date / late |
| --- | --- | --- |
| 2017–19 | 3–10 / 3 | 4 / 8 / 0 |
| 2020–21 | 2–6 / 3 | 2 / 4 / 2 |
| All | 2–10 / 3 | 6 / 12 / 2 |

The fixed lag backdates six public reports by 21 summed calendar days, including seven days for the shutdown-delayed 2019Q1 report. Equality on date is not equality in UTC hour. Keep the report as a separately versioned snapshot with its forecast target quarter. Compare revised expectations only at the same target (e.g. compare the May and August reports' forecasts **for the same GDP quarter**, not two rolling four-quarter horizons). For a future pilot, if there is only an Eastern calendar date, require the following midnight Eastern or later and document the residual receipt uncertainty; do not activate at UTC midnight at the start of publication day. These 20 release events are not thousands of independent hourly observations. Test with event-block uncertainty and matched controls, not repeated-hours confidence intervals. Nothing here establishes a predictive gain.

Reproduce with Node.js or a browser console:

```js
const rows = [
  ["2017-02-07", "2017-02-10"],
  ["2017-05-09", "2017-05-12"],
  ["2017-08-08", "2017-08-11"],
  ["2017-11-07", "2017-11-13"],
  ["2018-02-06", "2018-02-09"],
  ["2018-05-08", "2018-05-11"],
  ["2018-08-07", "2018-08-10"],
  ["2018-11-06", "2018-11-13"],
  ["2019-03-12", "2019-03-22"],
  ["2019-05-07", "2019-05-10"],
  ["2019-08-06", "2019-08-09"],
  ["2019-11-11", "2019-11-15"],
  ["2020-02-11", "2020-02-14"],
  ["2020-05-12", "2020-05-15"],
  ["2020-08-12", "2020-08-14"],
  ["2020-11-10", "2020-11-16"],
  ["2021-02-09", "2021-02-12"],
  ["2021-05-12", "2021-05-14"],
  ["2021-08-10", "2021-08-13"],
  ["2021-11-09", "2021-11-15"]
];
function check(Z) {
  const lag = Z.map(([d,r]) => (Date.parse(r)-Date.parse(d))/86400000).sort((a,b)=>a-b);
  return [lag[0],lag.at(-1),(lag[(lag.length-1)>>1]+lag[lag.length>>1])/2,
          lag.filter(x=>x>3).length,lag.filter(x=>x===3).length,lag.filter(x=>x<3).length,
          lag.reduce((a,x)=>a+Math.max(0,x-3),0)];
}
console.log(check(rows.slice(0,12)), check(rows.slice(12)), check(rows));
```
