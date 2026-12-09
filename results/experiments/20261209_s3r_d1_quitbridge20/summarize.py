"""Summarize linked original JOLTS editions."""
import json
from pathlib import Path
src=json.loads(Path(__file__).with_name("editions.json").read_text())
r=src["rows"]
assert [e["period"] for e in r]==[f"2020-{i:02}" for i in range(1,13)]
assert all(a["release_utc"]<b["release_utc"]<"2022" for a,b in zip(r,r[1:]))
out={}
for k in ("quits","layoffs"):
    d=[(b[k]["previous_thousands"]-a[k]["current_thousands"],b[k]["previous_pct"]==a[k]["current_pct"],a[k]["current_thousands"]) for a,b in zip(r,r[1:])]
    out[k]=dict(revision=[n for n,s,v in d],relative_pct=[100*n/v for n,s,v in d],hidden=sum(n!=0 and s for n,s,v in d),changes=sum(n!=0 for n,s,v in d))
assert out==src["revision_summary"]
print(json.dumps(out))
