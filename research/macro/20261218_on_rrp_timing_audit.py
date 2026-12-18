"""Audit bounded public NY Fed ON RRP timing metadata; makes two GETs."""
import collections
import hashlib
import json
import statistics
from datetime import datetime
from urllib.parse import urlencode
from urllib.request import urlopen


def audit(year):
    lo, hi = f"{year}-01-01", f"{year}-12-31"
    params = urlencode(dict(startDate=lo, endDate=hi,
                            operationTypes="Reverse Repo", term="overnight"))
    with urlopen("https://markets.newyorkfed.org/api/rp/results/search.json?" + params,
                 timeout=15) as response:
        raw = response.read()
    rows = json.loads(raw)["repo"]["operations"]
    assert all(lo <= x["operationDate"] <= hi for x in rows)
    selected = [x for x in rows
                if x["operationType"] == "Reverse Repo" and x["term"] == "Overnight"]
    counts = collections.Counter(x["operationDate"] for x in selected)
    lags, missing, other_day, unusual_close = [], [], [], []
    for row in selected:
        date, close, updated = (row["operationDate"], row.get("closeTime"),
                                row.get("lastUpdated"))
        if not (close and updated):
            missing.append(date)
            continue
        start = datetime.fromisoformat(date + "T" + close)
        end = datetime.fromisoformat(updated)
        # Compare as displayed; neither assign nor infer a timezone here.
        lags.append(int((end - start).total_seconds()))
        if start.date() != end.date():
            other_day.append((date, updated))
        if close != "13:15":
            unusual_close.append((date, close))
    lags.sort()
    return dict(year=year, source_sha256=hashlib.sha256(raw).hexdigest(),
                rows=len(rows), overnight_reverse_repo=len(selected),
                repeated_dates=sorted(x for x, count in counts.items() if count > 1),
                missing=missing, other_day=other_day, unusual_close=unusual_close,
                min_seconds=min(lags), median_seconds=statistics.median(lags),
                p95_seconds=lags[(95 * len(lags) - 1) // 100], max_seconds=max(lags))


if __name__ == "__main__":
    for year in (2020, 2021):
        print(json.dumps(audit(year)))
