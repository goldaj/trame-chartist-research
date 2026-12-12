import hashlib, json, math, sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from statistics import median, quantiles

if __name__ == "__main__":
    records = {}
    files = [
        ("7d5692ab7f5c84479afc976357fa54496ad1d25c7b4f52ff5f2d3d5a7a80a7b3", 1369),
        ("fe326bc1c6cd912f428646f46768f815b270211b5bd11cc0de88bc3824fcaa4c",456),
    ]
    assert len(sys.argv[1:]) == len(files)
    for path,(sha,n) in zip(sys.argv[1:],files):
        raw=Path(path).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==sha
        rows=json.loads(raw)["data"]
        assert len(rows)==n
        for row in rows:
            d=date.fromisoformat(row["time"][:10])+timedelta(days=1)
            assert d < date(2022,1,1) and d not in records
            records[d]=math.log(float(row["PriceUSD"]))*1e4
    assert (max(records)-min(records)).days+1==len(records)==1825
    level, delta=defaultdict(list),defaultdict(list)
    for d,v in sorted(records.items()):
        level[d.year].append(abs(v))
        prev=d-timedelta(days=1)
        if prev.year==d.year and prev in records:
            delta[d.year].append(abs(v-records[prev]))
    for yr,L in level.items():
        D=delta[yr]
        print(yr,len(L),len(D),f"{median(L):.3f}",f"{quantiles(L,n=10,method='inclusive')[-1]:.3f}",
              *(sum(z>=cut for z in v) for v in (L,D) for cut in (10,50)))
