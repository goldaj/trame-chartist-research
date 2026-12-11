from pathlib import Path
from statistics import median
from decimal import Decimal
from datetime import datetime,timezone
import hashlib,json,sys
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read as btc_read
D=86400;H=3600
date=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
b={}; ksha={}
for d in sys.argv[1:]:
    for p in sorted(Path(d).glob("*.json")):
        raw=p.read_bytes()
        ksha[p.name]=hashlib.sha256(raw).hexdigest()
        q=json.loads(raw)["result"]
        for t,x in zip(q["timestamp"],q["data"]["basis"],strict=True):
            assert t<1640995200 and t%H==0 and x is not None
            if t in b: assert b[t]==Decimal(x)
            b[t]=Decimal(x)
assert len(b)==4256 and all(y-x==H for x,y in zip(sorted(b),sorted(b)[1:]))
a,pin=tr.hourly(Path("."),54)
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
t,y,p,q=[a[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and t.max()<tr.END and np.all(t%H==0)
bf=Path("input");assert hashlib.sha256(tr.files(bf,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=btc_read("H1",bf,H)
x={int(v):float(c) for v,c in zip(ht,hx[:,3])}
assert all(bool(z)==(x[t0]>x[t0-H]) for t0,z in zip(t,y))
base=(q>p)
def sign(x):return int(x>0)-int(x<0)
def tok(o):
    stamps=[o-k*H for k in range(2,8)]
    assert all(t+2*H<=o for t in stamps)
    if any(t not in b for t in stamps):return None
    v=[b[t] for t in stamps]
    return (3*(sign(v[0]-v[2])+1)+sign(v[3]-v[5])+1,sign(v[0]),sign(v[0]-v[5]))
z=[]
for i,t0 in enumerate(t):
    o=int(t0)-H
    v=tok(o);h=tok(o-D)
    if v is not None and h is not None:
        z.append((i,v[0],v[1],v[2],h[0]))
idx,pair,level,slope,lag=map(np.asarray,zip(*z)); tt=t[idx]; yy=y[idx]; qq=q[idx]; pp=p[idx]; orig=tt-H; b0=base[idx]
split=date("2021-10-01");train=(tt<split-7*D); test=orig>=split
assert train.sum()>1500 and test.sum()>2100
def fit(tags,labels):
    key=list(zip(b0,tags));w={}
    for i in np.flatnonzero(train):
        s,n,ds=w.setdefault(key[i],(0.,0,set()))
        ds.add(orig[i]//D)
        w[key[i]]=(s+labels[i]-qq[i],n+1,ds)
    w={k:s/(n+64) for k,(s,n,ds) in w.items() if n>=40 and len(ds)>=7}
    return np.clip(qq+np.array([w.get(k,0.) for k in key]),0,1),len(w)
def ba(v,lab):
    if not lab.any() or lab.all():return float("nan")
    return .5*(v[lab].mean()+(~v[~lab]).mean())
arms={"CUT":qq};cells={}
for k,tags in [("only_cut",np.zeros(len(idx),int)),("pair",pair),("level",level),("slope",slope),("lag",lag)]:
    v,cells[k]=fit(tags,yy)
    altered=yy.copy();altered[test]=~altered[test]
    assert np.array_equal(v,fit(tags,altered)[0])
    arms[k]=v
def metrics(v,z):
    l=yy[z];h=v[z]>pp[z];r=b0[z]
    return dict(n=int(z.sum()),ba=float(ba(h,l)),brier=float(np.mean((v[z]-l)**2)),fixed=int(((h==l)&(r!=l)).sum()),harmed=int(((h!=l)&(r==l)).sum()))
week=((orig-split)//(7*D));buckets=[np.flatnonzero(test&(week==k)) for k in np.unique(week[test])]
rng=np.random.default_rng(20261211)
samples=[np.concatenate([buckets[j] for j in rng.integers(len(buckets),size=len(buckets))]) for _ in range(2000)]
result=dict(train=int(train.sum()),monitor=int(test.sum()),cells=cells,pins=ksha,results={})
ym=orig.astype("datetime64[s]").astype("datetime64[M]").astype(str)
for k,v in arms.items():
    h=v>pp
    diff=np.asarray([ba(h[z],yy[z])-ba(b0[z],yy[z]) for z in samples])
    result["results"][k]={"matched":metrics(v,test),"months":{m:metrics(v,test&(ym==m)) for m in set(ym[test])},"diff95":list(np.nanquantile(diff,[.025,.975]))}
print(json.dumps(result,indent=2,sort_keys=True))
