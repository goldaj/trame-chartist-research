from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
import numpy as np,csv,zipfile,io,sys,json,hashlib
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read as btc_read
H=3600
a,pin=tr.hourly(Path("."),54);t,y,p,q=[a[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
bf=Path("input");assert hashlib.sha256(tr.files(bf,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=btc_read("H1",bf,H); btc={int(s):float(x) for s,x in zip(ht,hx[:,3])}
assert len(t)==43800 and all(bool(z)==(btc[t0]>btc[t0-H]) for t0,z in zip(t,y))
base=dict(zip(map(int,t-H),zip(q>p,y))); sign=lambda z:int(z>0)-int(z<0)
coh=[]; pins={}
for f in sorted(Path(sys.argv[1]).glob("*.zip")):
    d=f.stem[-10:];assert d<"2022-01-01"
    start=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())
    pins[d]=hashlib.sha256(f.read_bytes()).hexdigest()
    with zipfile.ZipFile(f) as z:
        r=list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
    x={}
    for s in r:
        v=int(datetime.fromisoformat(s["create_time"]).replace(tzinfo=timezone.utc).timestamp())
        assert start<=v<start+86400 and v%300==0 and s["symbol"]=="BTCUSDT"
        a,b=Decimal(s["sum_open_interest"]),Decimal(s["sum_open_interest_value"])
        assert min(a,b)>0
        if v in x:assert x[v]==(a,b)
        x[v]=(a,b)
    for o in range(start,start+86400,H):
        seq=[o-i*H for i in (2,3,4)]
        if o not in base or not all(v in x for v in seq):continue
        assert max(seq)+2*H==o
        (a,b),(a1,b1),(a2,b2)=map(x.get,seq)
        s=sign(b*a1-b1*a)
        old=sign(b1*a2-b2*a1)
        p0,y0=base[o]
        vote=lambda b:p0 if not b else b>0
        coh.append((d,y0,p0,vote(s if a>a1 else 0),vote(s if b>b1 else 0),vote(old if a1>a2 else 0),vote(s)))
assert len(pins)==5
out={"pins":pins,"lots":{}}
for d in ["all"]+sorted(pins):
    rows=[r[1:] for r in coh if d=="all" or r[0]!=d]
    yy,b,*arms=[np.asarray(z) for z in zip(*rows)]
    out["lots"][d]={"n":len(yy)}
    for k,u in zip(("CUT","qty","notional","lag","mark"),[b]+arms):
        out["lots"][d][k]=dict(ba=float(.5*(u[yy].mean()+(~u[~yy]).mean())),fixed=int(((u==yy)&(b!=yy)).sum()),harmed=int(((u!=yy)&(b==yy)).sum()))
print(json.dumps(out,indent=2))
