# Treasury real yields: construction sensitivity before the December 2021 break

Date: 2026-12-18. Source-qualification diagnostic only. No BTC labels, forecasts, fitting, or 2022–2026 holdout inputs.

The U.S. Treasury switched its official nominal and real par curve from a quasi-cubic Hermite spline (HS) to monotone convex (MC) on **2021-12-06**. The pre-switch HS observations remain official. The [Treasury comparison sheet](https://home.treasury.gov/policy-issues/financing-the-government/yield-curve-methodology-change-information-sheet) provides [matched historical estimates from both methods](https://home.treasury.gov/system/files/221/fy2021-mc-vs-hs-combined.csv). These are a controlled method comparison, not evidence that the retrospective MC values were available at those historical times. [Treasury methodology](https://home.treasury.gov/policy-issues/treasury-borrowing/interest-rate-statistics/treasury-yield-curve-methodology) distinguishes the approximate 15:30 ET input quote and today's typical publication by 18:00 ET; it does not attest historical first receipt. [DFII10](https://fred.stlouisfed.org/series/DFII10) is an H.15 series, so a Treasury timestamp must not be assigned to that separate delivery channel without evidence.

## Paired check

251 matched Treasury dates, 2020-10-01 through 2021-09-30; 250 changes between successive table rows, not successive calendar days. Values interpreted in integer basis points. A zero is its own direction. This decomposition is nominal minus real **par** CMT, not proof of identity with another vendor's breakeven or with a zero-coupon inflation curve.

| Feature | Average MC minus HS (bp) | Min, max (bp) | Different levels / 251 | Changed direction / 250 | Strict reversal / 250 |
|---|---:|---:|---:|---:|---:|
| Real 10y | +2.661 | 0, +5 | 244 | 27 | 0 |
| Nominal 10y | −0.223 | −2, +1 | 102 | 11 | 0 |
| Nominal minus real 10y | −2.884 | −6, 0 | 245 | 31 | 0 |
| Real 10y minus 5y | +2.100 | −3, +8 | 217 | 61 | 6 |
| Real 30y minus 10y | −1.092 | −5, +3 | 191 | 61 | 5 |

Thus the tested 10y real direction changed status on 10.8% of transitions, but only to or from flat. Each slope changed status on 24.4%; some slopes genuinely flipped from increase to decrease or the reverse. These are engineering sensitivity statistics, not predictive scores. The observed mean difference is **MC minus HS**; the comparison sheet does not explicitly name the subtraction direction for the range it summarizes, so use the named CSV columns rather than infer that direction.

For directional grammar: retain method ID as metadata, use the dates' actual official versions, and flag changes whose endpoints cross the construction switch rather than interpret them as pure market changes. Preserve matched origins for any future comparison and qualify historical first-public availability before H+1 or D1 join. Test a predeclared flat/near-zero witness on future development cohorts; don't choose thresholds from the table above. No model was run and no new macro observations were admitted.

## Reproduce

Download the linked CSV to `comparison.csv`. The input SHA-256 was `d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d`. Standard-library Python, run in the directory containing the CSV:

```python
import csv
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import mean

path = Path("comparison.csv")
assert sha256(path.read_bytes()).hexdigest() == "d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d"
with path.open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
assert (len(rows), rows[0]["date"], rows[-1]["date"]) == (251, "10/1/2020", "9/30/2021")

features = {
    "real 10y": [(1, "real", "10yr")],
    "nominal 10y": [(1, "nominal", "10yr")],
    "nominal minus real 10y": [(1, "nominal", "10yr"), (-1, "real", "10yr")],
    "real 10y minus 5y": [(1, "real", "10yr"), (-1, "real", "5yr")],
    "real 30y minus 10y": [(1, "real", "30yr"), (-1, "real", "10yr")],
}
def sign(x):
    return int(x > 0) - int(x < 0)

def levels(series, components):
    return [
        sum(weight * int(100 * Decimal(row[f"{kind}_{series}_cmt_{term}"]))
            for weight, kind, term in components)
        for row in rows
    ]

for name, legs in features.items():
    h, m = levels("hs", legs), levels("mc", legs)
    d = [v - u for u, v in zip(h, m)]
    transitions = Counter(
        (sign(b - a), sign(y - x)) for a, b, x, y in zip(h, h[1:], m, m[1:])
    )
    print(name, round(mean(d), 3), min(d), max(d), sum(x != 0 for x in d),
          sum(n for (a, b), n in transitions.items() if a != b),
          sum(n for (a, b), n in transitions.items() if a * b == -1))
```
