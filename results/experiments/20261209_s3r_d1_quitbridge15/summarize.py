"""Reproduce the 2015 prior-month vintage comparisons."""
import json
from pathlib import Path
src=json.loads(Path(__file__).with_name("editions.json").read_text())
rows=src["rows"]
assert [r["period"] for r in rows]==[f"2015-{i:02}" for i in range(1,13)]
assert all(a["release_utc"]<b["release_utc"]<"2017" for a,b in zip(rows,rows[1:]))
out={}
for k in ("quits","layoffs"):
    pairs=[(b[k]["previous_thousands"]-a[k]["current_thousands"],round(b[k]["previous_pct"]-a[k]["current_pct"],1)) for a,b in zip(rows,rows[1:])]
    assert all(x for x,y in pairs)
    out[k]=dict(level=[x for x,y in pairs],rate=[y for x,y in pairs],hidden=sum(bool(x) and y==0 for x,y in pairs))
assert out==src["summary"]
print(json.dumps(out,indent=2))
