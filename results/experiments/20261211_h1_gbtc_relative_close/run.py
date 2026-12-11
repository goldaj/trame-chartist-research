from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np,json,hashlib,sys
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
SHORT={'2019-07-03','2019-11-29','2019-12-24','2020-11-27','2020-12-24','2021-11-26'}
ny=ZoneInfo("America/New_York");H=3600;D=24*H
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="b7411e0c43cb8bc9173e58402c2377f32d2bcffd98be35e87167d00370d02fd8"
q=json.loads(raw)["chart"]["result"][0]
v=[(datetime.fromtimestamp(t,ny).date().isoformat(),x) for t,x in zip(q["timestamp"],q["indicators"]["quote"][0]["close"])]
assert len(v)==757 and all(d<"2022-01-01" for d,x in v)
p=Path("input");assert hashlib.sha256(tr.files(p,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=read("H1",p,H);x={int(t):float(c) for t,c in zip(ht,hx[:,3])}
clock=lambda d,h=16:int(datetime.fromisoformat(d).replace(hour=h,tzinfo=ny).timestamp())
a,pin=tr.hourly(Path("."),54);t,y,p,q=[a[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and len(t)==43800
assert all(bool(z)==(x[t0]>x[t0-H]) for t0,z in zip(t,y))
base=dict(zip(map(int,t-H),zip(q>p,y)))
rel={}
for (a,m),(b,n) in zip(v,v[1:]):
    if a in SHORT or b in SHORT:continue
    v0=n/m;v1=x[clock(b)]/x[clock(a)]
    rel[b]=(v0/v1-1,v0-1,v1-1)
coh=[]
for i,(d,m) in enumerate(v[1:],1):
    e=v[i-1][0]
    if d not in rel or e not in rel:continue
    u=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())+D
    for o in range(u,u+6*H,H):
        if o not in base:continue
        assert clock(e)<clock(d)<o and o-clock(d)>=3*H and o+H<1640995200
        b,y=base[o]
        vote=lambda a: a>0 if abs(a)>=.01 else b
        coh.append((d,y,b,*map(vote,rel[d]),vote(rel[e][0])))
cohort,y,b,*arms=[np.asarray(z) for z in zip(*coh)];out={}
def ba(t,u):return .5*(t[u].mean()+(~t[~u]).mean())
for year in ["all","2019","2020","2021"]:
    w=np.ones(len(y),bool) if year=="all" else np.char.startswith(cohort,year)
    out[year]=dict(n=int(w.sum()),sessions=len(set(cohort[w])))
    for k,t in zip(("CUT","relative","gbtc","btc","late"),[b]+arms):
        out[year][k]=dict(ba=float(ba(t[w],y[w])),fixed=int(((t==y)&(b!=y)&w).sum()),harmed=int(((t!=y)&(b==y)&w).sum()))
groups=[np.flatnonzero(cohort==d) for d in np.unique(cohort)]
rng=np.random.default_rng(20261211);dif=[]
for _ in range(2000):
    w=np.concatenate([groups[i] for i in rng.integers(len(groups),size=len(groups))])
    dif.append(ba(arms[0][w],y[w])-ba(b[w],y[w]))
out["relative_diff95"]=np.quantile(dif,[.025,.975]).tolist()
print(json.dumps(out,indent=2))
