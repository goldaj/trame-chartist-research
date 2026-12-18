"""Audit only Binance's April 2022 aggregate-trade checksum changelog."""
import collections
import csv
import hashlib
import io
import re
import sys
import zipfile
from pathlib import Path

payload = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(payload).hexdigest() == "785419ea3bf9d5af6d75d1d49a5c7df735fff144f4a8572f4df26f95a9aeb7a4"
with zipfile.ZipFile(io.BytesIO(payload)) as z:
    with z.open("2022-04-21_aggregate_trade_updates.csv") as f:
        rows = list(csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig")))
years = collections.Counter()
selected = collections.defaultdict(list)
for row in rows:
    path = row["File Path"]
    name = re.search(r"-(20(?:17|18|19|20|21))-\d\d(?:-\d\d)?\.zip$", path)
    if not name:
        continue
    year = int(name.group(1))
    old = row["Original File Checksum"].split()[0]
    new = row["New File Checksum"].split()[0]
    assert re.fullmatch(r"[a-f\d]{64}", old) and re.fullmatch(r"[a-f\d]{64}", new)
    assert old != new
    years[year] += 1
    for sym in ("BTCUSDT", "ETHUSDT", "ZECUSDT"):
        if f"/{sym}/" in path:
            selected[sym].append(path)
print({"all_records": len(rows), "records_2017_2021": sum(years.values()),
       "years": dict(sorted(years.items())), "selected": dict(selected)})
