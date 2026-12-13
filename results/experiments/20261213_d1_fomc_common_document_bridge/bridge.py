"""Calendar-only diagnostic; no fit or observations outside 2021."""
import calendar, datetime as dt, hashlib, json, pathlib, random, sys
import numpy as np
p=pathlib.Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
d=np.load(p)
u=dt.timezone.utc
stamp=lambda y,m,day,h=0:int(dt.datetime(y,m,day,h,tzinfo=u).timestamp())
tt=d["t"].astype(np.int64)-3600
sel=(tt>=stamp(2021,1,1))&(tt<stamp(2022,1,1))
t=tt[sel]; y=d["y"][sel]
wrong=(d["cut"][sel]>d["prior"][sel])!=(y==1)
assert len(set(t))==len(t) and set(y)=={0,1}
w=np.where(y==1,0.5/sum(y==1),0.5/sum(y==0))
events=[]
for v in json.loads(pathlib.Path(sys.argv[2]).read_text()):
    k=dt.date.fromisoformat(v["release"])
    if k.year!=2021: continue
    h={"EST":20,"EDT":19}[v["zone"]]
    days=[dt.date(k.year,k.month,j) for j in range(1,calendar.monthrange(k.year,k.month)[1]+1)]
    events.append((stamp(k.year,k.month,k.day,h),[stamp(q.year,q.month,q.day,h) for q in days if q.weekday()==k.weekday() and q!=k]))
assert len(events)==len({a for a,_ in events})==7
rng=random.Random(13122026)
result={"cohort":len(t),"base":float(1-w[wrong].sum()),"docs":len(events),"panels":{}}
idx={int(v):i for i,v in enumerate(t)}
def support(a,n):
    return [idx[a+i*3600] for i in range(n) if a+i*3600 in idx]
def gain(inds):
    z=np.asarray(inds,dtype=np.int64)
    return float(w[z[wrong[z]]].sum())
from itertools import permutations
q=pathlib.Path(sys.argv[3])
assert hashlib.sha256(q.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
daily=np.load(q)
day=daily["t"]
m=(day>=stamp(2021,1,1))&(day<stamp(2022,1,1))
dw=(daily["additive"][m]>daily["prior"][m])!=(daily["y"][m]==1)
di={int(j)-86400:i for i,j in enumerate(day[m])}
assert len(di)==365
hc=[];dc=[]
for a,_ in events:
    hh=support(a,24)
    dd=[di[(a//86400+i+1)*86400] for i in range(3)]
    assert len(hh)==24 and len(dd)==3
    hc.append(int(wrong[hh].sum()));dc.append(int(dw[dd].sum()))
def rank(v):
    return np.array([sum(q<x for q in v)+(sum(q==x for q in v)-1)*.5 for x in v])
def rho(a,b):
    x=rank(a);z=rank(b);x-=x.mean();z-=z.mean()
    w=np.linalg.norm(x)*np.linalg.norm(z)
    return 0. if not w else float(x@z/w)
r=rho(hc,dc)
null=[rho(hc,v) for v in permutations(dc)]
loo=[rho(hc[:j]+hc[j+1:],dc[:j]+dc[j+1:]) for j in range(len(dc))]
print(json.dumps(dict(documents=len(hc),h_errors=sum(hc),d_errors=sum(dc),h_n=7*24,d_n=7*3,rho=r,n_ge=sum(abs(x)>=abs(r)-1e-14 for x in null),n_null=len(null),loo_min=min(loo),loo_max=max(loo),constant_rank=bool(len(set(hc))<2 or len(set(dc))<2)),indent=2))
