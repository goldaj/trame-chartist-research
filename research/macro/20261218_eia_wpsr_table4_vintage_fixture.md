# EIA Table 4: a five-issue vintage and rounding fixture

2026-12-18, source qualification only. From the [WPSR archive](https://www.eia.gov/petroleum/supply/weekly/archive/), inspect only Table 4 CSV from five 2021 issue dates. These are frozen issue artifacts, not re-querying the latest time series. Use the row for commercial crude stocks **excluding** the Strategic Petroleum Reserve, not total stocks or the SPR row. The [January 22 issue](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_01_22/wpsr_2021_01_22.php) is a delayed issue; its first stock column refers to January 15 and the second to January 8. The issue's column dates are observations, not availability.

On all three overlaps between successive sampled issues, the first stock level from the earlier issue matched the second level from the later issue exactly at CSV precision. This is not a proof of no revisions elsewhere. In **three of five** issues, subtracting the two printed levels differed from the separately published weekly change by exactly **0.001 million barrels** (1,000 barrels). The direction did not change in these five cases. Use the published Difference field when reproducing the contemporaneous reported change, and do not infer greater precision or an explanation from the numerical mismatch alone.

| Issue | Observation ending | Earlier close | Reported change, million barrels | Reported minus subtraction |
|---|---|---|---:|---:|
| 2021-01-13 | 2021-01-08 | 2021-01-01 | −3.247 | +0.001 |
| 2021-01-22 | 2021-01-15 | 2021-01-08 | +4.351 | −0.001 |
| 2021-01-27 | 2021-01-22 | 2021-01-15 | −9.910 | 0 |
| 2021-07-08 | 2021-07-02 | 2021-06-25 | −6.866 | 0 |
| 2021-07-14 | 2021-07-09 | 2021-07-02 | −7.897 | −0.001 |

## Reproduce

Retrieve each daily CSV at `https://www.eia.gov/petroleum/supply/weekly/archive/2021/<date>/csv/table4.csv`, with date formatted as below. Hold the exact issue; qualify channel and timing separately using the [release-date audit](20261218_eia_wpsr_archive_release_clock.md). The observation sample spans two short and deliberately chosen chains around delayed issues, not all five independent weeks. No historic first-second receipt or surprise consensus was measured, and no market data, fit, score or reserve were used.

```python
import csv
from decimal import Decimal
from hashlib import sha256
from pathlib import Path

hashes = {
 "2021_01_13": "fb99685ef1afa03f3d67e0e9840346241f1631da4c9791abefc01fcdb6753857",
 "2021_01_22": "22b61e68dca4216ff1fc885d99cc959079a76fa89c80962d506fc61c5a5e683a",
 "2021_01_27": "75ad91cb55e6bba392d92f0a4dd3376f3d7f7fbad2190bd1b85b4fa47e673b87",
 "2021_07_08": "bc86e0fd25dd41027f170abd73f1bbc2f4f633ae3bd7d5778baa315db29ad61b",
 "2021_07_14": "97860cdd2bdf176af2c075df35e10b14057eb8640d36655cd67146bb44cf6034",
}
num = lambda x: Decimal(x.replace(",", ""))
past = {}
for issue, h in hashes.items():
    p = Path(issue + ".csv")
    assert sha256(p.read_bytes()).hexdigest() == h
    with p.open(newline="") as stream:
        r = csv.reader(stream)
        header = next(r)
        item = next(row for row in r if row[0] == "Commercial (Excluding SPR)")
    x, y, d = map(num, item[1:4])
    if header[2] in past:
        assert past[header[2]] == y
    past[header[1]] = x
    print(issue, header[1], header[2], d, d - (x-y))
```
