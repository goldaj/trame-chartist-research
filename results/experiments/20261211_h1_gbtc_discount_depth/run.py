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
from datetime import date
H=3600
xx={int(t):bar for t,bar in zip(ht,hx)}
start=date(2020,12,31);anchor=607039.48515191/638906600
panel=[]; day=[]; btc=[]
for d,c in v:
    if d<"2021-03-06":continue
    day.append(d);btc.append(None)
    if d in SHORT:panel.append((None,None,None));continue
    t=clock(d);idx=[t-i*H for i in range(24)]
    if not all(i in xx for i in idx):
        panel.append((None,None,None));continue
    vals=np.stack([xx[i] for i in idx]);shares=anchor*(1-.02/365)**((date.fromisoformat(d)-start).days)
    prices=vals[0,3], vals[:,3].mean(),np.average(vals[:,1:4].mean(1),weights=vals[:,4])
    btc[-1]=prices[1]
    spot,mean,weighted=[c/(.90334236*shares*p)-1 for p in prices]
    panel.append((spot,mean,weighted))
arc,pin=tr.hourly(Path("."),54);t,y,p,q=[arc[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and len(t)==43800
assert all(bool(z)==(x[t0]>x[t0-H]) for t0,z in zip(t,y))
base=dict(zip(map(int,t-H),range(len(t))))
def sign(x,y):return int(x>y)-int(x<y)
def token(a,b):
    s=[sign(x,y) for x,y in zip(a,b)]
    return s[1] if s[1]==s[2] else 0
coh=[]
for i in range(2,len(day)):
    a,b,c=panel[i],panel[i-1],panel[i-2]
    if any(v[0] is None for v in (a,b,c)):continue
    u=int(datetime.fromisoformat(day[i]).replace(tzinfo=timezone.utc).timestamp())+D
    for o in range(u,u+6*H,H):
        if o not in base:continue
        assert clock(day[i])<=o-3*H and o+H<1640995200
        coh.append((base[o],u,token(a,b),sign(a[0],b[0]),sign(btc[i],btc[i-1]),token(b,c)))
idx,sessions,f,spot,bfilt,lag=map(np.asarray,zip(*coh));tt=t[idx];yy=y[idx];qq=q[idx];pp=p[idx];orig=tt-H;b0=qq>pp
split=int(datetime(2021,9,1,tzinfo=timezone.utc).timestamp());train=(tt<split-7*D);test=orig>=split
assert train.sum()>600 and test.sum()>400
def fit(tags,labels):
    key=list(zip(b0,tags));w={}
    for i in np.flatnonzero(train):
        s,n,ds=w.setdefault(key[i],(0.,0,set()))
        ds.add(sessions[i])
        w[key[i]]=(s+labels[i]-qq[i],n+1,ds)
    w={k:s/(n+64) for k,(s,n,ds) in w.items() if n>=36 and len(ds)>=6}
    return np.clip(qq+np.array([w.get(k,0.) for k in key]),0,1),len(w)
def ba(v,lab):
    if not lab.any() or lab.all():return float("nan")
    return .5*(v[lab].mean()+(~v[~lab]).mean())
arms={"CUT":qq};cells={}
for k,tags in [("only_cut",np.zeros(len(idx),int)),("agreement",f),("spot",spot),("btc_filtered",bfilt),("lag",lag)]:
    v,cells[k]=fit(tags,yy)
    altered=yy.copy();altered[test]=~altered[test]
    assert np.array_equal(v,fit(tags,altered)[0])
    arms[k]=v
def metrics(v,z):
    l=yy[z];h=v[z]>pp[z];r=b0[z]
    return dict(n=int(z.sum()),ba=float(ba(h,l)),brier=float(np.mean((v[z]-l)**2)),fixed=int(((h==l)&(r!=l)).sum()),harmed=int(((h!=l)&(r==l)).sum()))
buckets=[np.flatnonzero(test&(sessions==k)) for k in np.unique(sessions[test])]
rng=np.random.default_rng(20261211)
samples=[np.concatenate([buckets[j] for j in rng.integers(len(buckets),size=len(buckets))]) for _ in range(2000)]
result=dict(train=int(train.sum()),monitor=int(test.sum()),cells=cells,pins={"gbtc":hashlib.sha256(raw).hexdigest()},results={})
ym=orig.astype("datetime64[s]").astype("datetime64[M]").astype(str)
for k,v in arms.items():
    h=v>pp
    diff=np.asarray([ba(h[z],yy[z])-ba(b0[z],yy[z]) for z in samples])
    result["results"][k]={"matched":metrics(v,test),"months":{m:metrics(v,test&(ym==m)) for m in set(ym[test])},"diff95":list(np.nanquantile(diff,[.025,.975]))}
print(json.dumps(result,indent=2,sort_keys=True))
