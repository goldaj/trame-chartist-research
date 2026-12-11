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
a,pin=tr.daily_record(Path("."),38)
t,y,p,q=[a[k] for k in ("t","y","prior","additive")]
assert pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b" and len(t)==1826
days={k//D:v for k,v in x.items() if k%D==0 and all(k-j*H in x for j in range(24))}
assert all(bool(z)==(days[t0//D]>days[t0//D-1]) for t0,z in zip(t,y))
base=dict(zip(map(int,t-D),range(len(t))))
rel={}
for (a,m),(b,n) in zip(v,v[1:]):
    if a in SHORT or b in SHORT:continue
    v0=n/m;v1=x[clock(b)]/x[clock(a)]
    rel[b]=(v0/v1-1,v0-1,v1-1)
coh=[]
sign=lambda p,q:int(p>q)-int(p<q)
for i,(d,m) in enumerate(v[3:],3):
    e,f=v[i-1][0],v[i-2][0]
    if not all(a in rel for a in (d,e,f)):continue
    u=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())+D
    if u not in base:continue
    assert clock(f)<clock(e)<clock(d)<u and u-clock(d)>=3*H and u+D<1640995200
    coh.append((base[u],sign(rel[d][0],rel[e][0]),sign(rel[d][0],0),sign(rel[d][2],rel[e][2]),sign(rel[e][0],rel[f][0])))
idx,delta,level,btc_only,lag=map(np.asarray,zip(*coh)); tt=t[idx]; yy=y[idx]; qq=q[idx]; pp=p[idx]; orig=tt-D; b0=qq>pp
split=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp());train=(tt<split-7*D); test=orig>=split
assert train.sum()>400 and test.sum()>220
def fit(tags,labels):
    key=list(zip(b0,tags));w={}
    for i in np.flatnonzero(train):
        s,n=w.get(key[i],(0.,0))
        w[key[i]]=(s+labels[i]-qq[i],n+1)
    w={k:s/(n+24) for k,(s,n) in w.items() if n>=16}
    return np.clip(qq+np.array([w.get(k,0.) for k in key]),0,1),len(w)
def ba(v,lab):
    if not lab.any() or lab.all():return float("nan")
    return .5*(v[lab].mean()+(~v[~lab]).mean())
arms={"TWIN":qq};cells={}
for k,tags in [("only_twin",np.zeros(len(idx),int)),("delta",delta),("level",level),("btc_only",btc_only),("lag",lag)]:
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
result=dict(train=int(train.sum()),monitor=int(test.sum()),cells=cells,pins={"gbtc":hashlib.sha256(raw).hexdigest()},results={})
ym=orig.astype("datetime64[s]").astype("datetime64[M]").astype(str)
for k,v in arms.items():
    h=v>pp
    diff=np.asarray([ba(h[z],yy[z])-ba(b0[z],yy[z]) for z in samples])
    result["results"][k]={"matched":metrics(v,test),"months":{m:metrics(v,test&(ym==m)) for m in set(ym[test])},"diff95":list(np.nanquantile(diff,[.025,.975]))}
print(json.dumps(result,indent=2,sort_keys=True))
