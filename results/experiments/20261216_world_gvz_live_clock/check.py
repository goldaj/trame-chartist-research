"""Read the pre-2022 FRED Table Data extraction (DATE | VALUE) from stdin."""
from datetime import date
import json,re,sys

launch=date(2008,8,1)
rows={}
for line in sys.stdin:
    if re.search(r"\bDate Range\b",line):
        continue
    mo=re.search(r"\b(2008-\d\d-\d\d)\s*\|\s*(\d+\.\d+|\.)(?=\s|$)",line)
    if mo and date.fromisoformat(mo[1])<launch:
        assert mo[1] not in rows
        rows[mo[1]]=mo[2]!="."
assert len(rows)==43 and sum(rows.values())==42
print(json.dumps(dict(dates=len(rows),numeric_closes=sum(rows.values()),first=min(rows),last=max(rows),live_start=launch.isoformat())))
