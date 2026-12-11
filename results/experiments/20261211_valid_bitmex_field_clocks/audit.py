from datetime import datetime
import csv,gzip,sys,json
from pathlib import Path
from collections import Counter
FIELD=("markPrice","indicativeSettlePrice","openInterest")
for arg in sys.argv[1:]:
    p=Path(arg)
    if p.suffix==".ndjson":
        n=Counter()
        for line in p.open('rb'):
            if not line.strip():continue
            t,s=line.split(b" ",1)
            assert datetime.fromisoformat(t.decode().replace("Z","+00:00")).year<2022
            q=json.loads(s)
            if q.get("table")!="instrument":continue
            for x in q.get("data",[]):
                if x.get("symbol")!="XBTUSD":continue
                n["instrument"]+=1
                n["all_three"]+=all(k in x for k in FIELD)
                for k in FIELD:n[k]+=k in x
        print(p.name,json.dumps(dict(n)))
    else:
        n=Counter(); last=None
        with gzip.open(p,"rt") as f:
            for x in csv.DictReader(f):
                t=int(x["local_timestamp"])
                assert 0<t<1640995200*1000000
                r=tuple(x[k] for k in ("mark_price","index_price","open_interest"))
                if last is not None:
                    d=[x!=y for x,y in zip(r,last)]
                    n["adjacent"]+=1
                    n["change_all"]+=all(d)
                    n["change_none"]+=not any(d)
                    n["change_only_one"]+=sum(d)==1
                last=r
        print(p.name,json.dumps(dict(n)))
