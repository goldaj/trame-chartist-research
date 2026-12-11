from datetime import datetime,timedelta
from decimal import Decimal
import csv,zipfile,io,json,sys
def sign(a,b):return int(a>b)-int(a<b)
total={}
for p in sys.argv[1:]:
    with zipfile.ZipFile(p) as z:
        r=list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
    v={}
    for x in r:
        t=datetime.fromisoformat(x["create_time"])
        assert t.date().isoformat()<"2022-01-01"
        q,n=Decimal(x["sum_open_interest"]),Decimal(x["sum_open_interest_value"])
        val=(q,n,n/q)
        if t in v:assert v[t]==val
        v[t]=val
    a=min(v).replace(hour=0,minute=0,second=0)
    assert a in v and all(t<a+timedelta(days=1) for t in v)
    total[a.date().isoformat()]={}
    for g in (5,15,30,60,120):
        t=a+timedelta(days=1,minutes=-g)
        if t not in v:
            total[a.date().isoformat()][g]=None;continue
        s=[sign(x,y) for x,y in zip(v[t],v[a])]
        total[a.date().isoformat()][g]={"quantity_notional_agree":s[0]==s[1],"quantity":s[0],"price":s[2]}
for k in (5,15,30,60,120):
    rows=[v[k] for v in total.values() if v[k] is not None]
    ref=[(d,r[k]) for d,r in total.items() if r[k] is not None and r[5] is not None]
    print(json.dumps({"guard_minutes":k,"coverage":len(rows),"quantity_notional_conflicts":sum(not r["quantity_notional_agree"] for r in rows),"quantity_changes_vs_5min":sum(r["quantity"]!=total[d][5]["quantity"] for d,r in ref),"price_changes_vs_5min":sum(r["price"]!=total[d][5]["price"] for d,r in ref)}))
