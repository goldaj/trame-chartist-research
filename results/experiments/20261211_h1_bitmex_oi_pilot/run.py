from bisect import bisect_left
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
import numpy as np,csv,gzip,sys,json,hashlib
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read as btc_read
H=3600;U=10**6
dates={'2019-06-01','2020-03-01','2020-06-01','2020-09-01','2020-12-01','2021-11-01'}
a,pin=tr.hourly(Path("."),54)
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
t,y,p,q=[a[k] for k in ("t","y","prior","cut")]
bf=Path("input");assert hashlib.sha256(tr.files(bf,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=btc_read("H1",bf,H); btc={int(s):float(x) for s,x in zip(ht,hx[:,3])}
assert all(bool(z)==(btc[t0]>btc[t0-H]) for t0,z in zip(t,y))
base=dict(zip(map(int,t-H),zip(q>p,y))); sign=lambda z:int(z>0)-int(z<0)
coh=[]; seen=set(); pins={}
for d in sys.argv[1:]:
    for pth in sorted(Path(d).glob("*.csv.gz")):
        d0=pth.name.removesuffix(".csv.gz")
        assert d0 in dates and d0 not in seen;seen.add(d0)
        pins[d0]=hashlib.sha256(pth.read_bytes()).hexdigest()
        start=int(datetime.fromisoformat(d0).replace(tzinfo=timezone.utc).timestamp())
        rows=[]; tt=[]; old=None; last=[None]*3
        with gzip.open(pth,"rt") as f:
            for x in csv.DictReader(f):
                ts=int(x["local_timestamp"])
                assert start*U<=ts<(start+24*H)*U<1640995200*U
                v=tuple(Decimal(x[k]) for k in ("mark_price","index_price","open_interest"))
                assert all(a>0 for a in v)
                for j,u in enumerate(v):
                    if old is not None and u!=old[j]:last[j]=ts
                tt.append(ts);rows.append((v,tuple(last)));old=v
        assert tt==sorted(tt)
        snap={}
        for o in range(start+H,start+24*H,H):
            j=bisect_left(tt,o*U)-1
            if j<0 or o*U-tt[j]>60*U:continue
            val,ages=rows[j]
            if any(s is None or o*U-s>900*U for s in ages):continue
            assert tt[j]<o*U and all(s<=tt[j] for s in ages)
            snap[o]=val
        for o in snap:
            if o not in base or o-H not in snap or o-2*H not in snap:continue
            (m,i,n),(m1,i1,n1),(m2,i2,n2)=snap[o],snap[o-H],snap[o-2*H]
            f=sign(m*i1-m1*i)
            l=sign(m1*i2-m2*i1)
            b,y0=base[o]
            fallback=lambda signal:b if not signal else signal>0
            coh.append((d0,y0,b,fallback(f if n>n1 else 0),fallback(f),fallback(l if n1>n2 else 0),fallback(sign(i-i1) if n>n1 else 0)))
assert seen==dates
out={"pins":pins,"lots":{}}
for d in ["all"]+sorted(dates):
    sub=[r for r in coh if d=="all" or r[0]!=d]
    yy,b,*arms=[np.asarray(z) for z in zip(*(r[1:] for r in sub))]
    out["lots"][d]={"n":len(yy)}
    for k,u in zip(("CUT","joint","only_basis","lag","index_oi"),[b]+arms):
        out["lots"][d][k]=dict(ba=float(.5*(u[yy].mean()+(~u[~yy]).mean())),fixed=int(((u==yy)&(b!=yy)).sum()),harmed=int(((u!=yy)&(b==yy)).sum()))
print(json.dumps(out,indent=2))
