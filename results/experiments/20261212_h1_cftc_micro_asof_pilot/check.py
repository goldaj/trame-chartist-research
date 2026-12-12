from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import sys,json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
D=86400;H=3600
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
clock=json.loads(Path(sys.argv[1]).read_text());raw=Path(sys.argv[2]).read_bytes()
assert sha256(raw).hexdigest()=="767e29102bf5b7e70a60d6c0868b2b779e2a2caeea7f55856c5d32892d35a269"
dd={}
for r in json.loads(raw):
    a=r["report_date_as_yyyy_mm_dd"][:10];c=r["cftc_contract_market_code"];n=int(r["open_interest_all"])
    s=dd.setdefault(a,{})
    assert c not in s and c in ("133741","133742")
    s[c]=n
assert len(dd)==len(clock)==35 and all(len(v)==2 for v in dd.values())
rows=[x for x in clock if x["gate"]<"2022-01-01"]
gate=np.array([dt(x["gate"]) for x in rows]);v=np.array([[dd[x["observed"]][j] for j in ("133741","133742")] for x in rows])
a,b=np.diff(v,axis=0).T
micro=v[:,1]/(v[:,0]*50+v[:,1])
sig=np.sign(np.c_[a,a*50+b,a+b,np.diff(micro)])
assert len(sig)==33
d,pin=tr.hourly(Path("."),54)
t,y,p,q=[d[k] for k in ("t","y","prior","cut")];o=t-H
assert len(t)==43800 and pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
u,vv=read("H1",Path("input"),H);cx=dict(zip(u,vv[:,3]))
assert all(bool(z)==(cx[t0]>cx[t0-H]) for t0,z in zip(t,y))
idx=np.searchsorted(gate,o,side="right")-1
mask=(idx>=2)&(o-gate[np.maximum(idx,0)]<48*H)
train=mask&(t<dt("2021-09-01"))
ev=mask&(o>=dt("2021-09-04"))
y=y.astype(bool);base=q>p
s=sig[np.maximum(idx-1,0)];lag=sig[np.maximum(idx-2,0)]
u,ind,counts=np.unique(idx[train],return_inverse=True,return_counts=True)
w=1./counts[ind];w/=w.sum()
def fit(x,yy):
    c=np.c_[np.ones(len(t)),x]
    a=c[train];z=yy[train]-q[train]
    penalty=.1*np.eye(c.shape[1]);penalty[0,0]=0
    f=np.linalg.solve((a.T*w)@a+penalty,(a.T*w)@z)
    return np.clip(q[ev]+.5*(c[ev]@f),0,1)
a0=np.zeros((len(t),0))
X={"constant":a0,"standard":s[:,[0]],"btc_unit":s[:,[1]],"raw":s[:,[2]],
   "share":s[:,[0,3]],"lag":lag[:,[0,3]]}
yy=y[ev];yp=y.copy();yp[ev]=~yp[ev]
arms={"CUT":q[ev]}
for k,x in X.items():
    arms[k]=fit(x,y);assert np.array_equal(arms[k],fit(x,yp))
m,inv=np.unique(idx[ev],return_inverse=True)
draw=np.random.default_rng(20261212).integers(len(m),size=(2000,len(m)))
def stat(v):
    h=v>p[ev];s=np.stack([np.bincount(inv,weights=j) for j in (h&yy,yy,~h&~yy,~yy)],axis=1)
    ba=lambda a:(a[...,0]/a[...,1]+a[...,2]/a[...,3])/2
    return ba(s.sum(0)),ba(s[draw].sum(axis=1))
_,ref=stat(arms["CUT"]);out={}
for k,z in arms.items():
    v,boot=stat(z);h=z>p[ev];b=base[ev]
    out[k]=dict(ba=float(v),brier=float(np.mean((z-yy)**2)),ci=np.quantile(boot-ref,[.025,.975]).tolist(),
     fixed=int(sum((h==yy)&(b!=yy))),harmed=int(sum((h!=yy)&(b==yy))))
print(json.dumps(dict(train=int(sum(train)),train_editions=len(u),ev=int(sum(ev)),ev_editions=len(m),out=out),sort_keys=True))

oracle=np.where(mask,y,base)
baf=lambda a:float((a[y].mean()+(~a[~y]).mean())/2)
print(json.dumps(dict(full_base=baf(base),full_ceiling=baf(oracle),covered=int(sum(mask)),fixes=int(sum(mask&(base!=y))))))
