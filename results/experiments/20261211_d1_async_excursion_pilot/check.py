from datetime import datetime,timezone
from pathlib import Path
import runpy,sys,json,math
import numpy as np
from research.token_grammar import triscope as tr
from research.trame_parallel.valid_midnight_marker import check_midnight
_,parser,source=sys.argv
sys.argv=[parser,source]
base=runpy.run_path(parser)
encode,utc,days,parse,reverse,x=[base[k] for k in ("encode","utc","days","parse","reverse","x")]
D=86400;H=3600
cutoff=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
check_midnight(cutoff)
d,pin=tr.daily_record(Path("."),38)
t,y,prior,q=(d[k] for k in ("t","y","prior","additive"))
assert pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b" and len(t)==1826 and max(t)<1640995200
assert all(t0%D==0 and all(t0-j*H in x for j in range(48)) and bool(z)==(x[t0]>x[t0-D]) for t0,z in zip(t,y))
ix=dict(zip(t-D, range(len(t))));rows=[]
for a,b in zip(days,days[1:]):
    u=utc(b)
    if u not in ix:continue
    z=encode(a,b,u)
    if z is None:continue
    s,_,end=parse(z); rev=parse(reverse(z))[0]
    rows.append((ix[u],(b-a).days>=3,end,rev,s))
idx,duration,terminal,back,ex=np.asarray(rows,int).T
orig=t[idx]-D; y=y[idx].astype(bool); p=prior[idx]; q=q[idx]
cand=q>p; train=t[idx]<cutoff-7*D; ev=orig>=cutoff
assert train.sum()>450 and ev.sum()>230 and np.all(t[idx][train]<orig[ev].min())
def fit(z,y):
    keys=list(zip(cand,duration,z))
    seen={}
    for i in np.flatnonzero(train):
        s,n=seen.get(keys[i],(0.,0))
        seen[keys[i]]=s+y[i]-q[i],n+1
    w={k:s/(n+24) for k,(s,n) in seen.items() if n>=16}
    return np.clip(q+np.array([w.get(k,0) for k in keys]),0,1),len(w)
a={"TWIN":(q,0)}
yp=y.copy();yp[ev]=~yp[ev]
for k,v in (("duration",np.zeros(len(orig))),("terminal",terminal),("reverse",back),("excursion",ex)):
    a[k]=fit(v,y)
    assert np.array_equal(a[k][0],fit(v,yp)[0])
nweek=((orig-cutoff)//(7*D)); buckets=[np.flatnonzero(ev&(nweek==m)) for m in np.unique(nweek[ev])]
rng=np.random.default_rng(20261211)
draw=[np.concatenate([buckets[j] for j in v]) for v in rng.integers(len(buckets),size=(2000,len(buckets)))]
def ba(resp,lab):return (resp[lab].mean()+(~resp[~lab]).mean())/2
out={}
for k,(v,n) in a.items():
    h=v>p
    diff=np.array([ba(h[z],y[z])-ba(cand[z],y[z]) for z in draw])
    out[k]=dict(ba=float(ba(h[ev],y[ev])), brier=float(np.mean((v[ev]-y[ev])**2)), fixed=int((ev&(h==y)&(cand!=y)).sum()),harmed=int((ev&(h!=y)&(cand==y)).sum()), cells=n, ci95=list(np.quantile(diff,[.025,.975])))
print(json.dumps(dict(train=int(train.sum()),monitor=int(ev.sum()),weeks=len(buckets),results=out),sort_keys=True))
