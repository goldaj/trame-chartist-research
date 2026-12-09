"""Report consecutive JOLTS vintage revisions, without market data."""
from pathlib import Path
import json
rows=json.loads(Path(__file__).with_name("editions.json").read_text())["rows"]
assert [r["period"] for r in rows]==[f"2017-{i:02}" for i in range(1,13)]
assert all(a["release_utc"]<b["release_utc"]<"2019" for a,b in zip(rows,rows[1:]))
assert sum(r["annual_benchmark_notice"] for r in rows)==1 and rows[0]["annual_benchmark_notice"]
for k in ("quits","layoffs"):
    pairs=[(b[k]["previous_thousands"]-a[k]["current_thousands"],a[k]["current_pct"]==b[k]["previous_pct"]) for a,b in zip(rows,rows[1:])]
    print(k, [n for n, same in pairs], sum(n!=0 for n, same in pairs), sum(n!=0 and same for n,same in pairs))
