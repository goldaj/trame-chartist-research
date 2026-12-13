from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np
import hashlib,sys,json
H=86400
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def check(f,h):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
def sig(x):return 1/(1+np.exp(-x))
import csv,gzip
def feat(v):
    u=v-v[0]; R=u-np.linspace(0,u[-1],len(u)); z=R[1:-1]
    d=np.sum(abs(np.diff(u))); amp=np.ptp(z)
    if d<1e-14:return [0.]*4
    dt=lambda x:(np.argmin(x)-np.argmax(x))/(len(x)-1)
    w=0. if amp<1e-14 else min(amp/d,1.)
    return [w*dt(z),w,u[-1]/d,w*dt(u[1:-1])]
v=np.array([0.,.03,.01,-.02,0.])
assert np.isclose(feat(v)[0],-feat(-v)[0]) and np.isclose(feat(v)[0],-feat(v[::-1])[0])
assert feat(np.linspace(0,.01,25))[0]==0.
def measure(t,y,a,b,p,q):
    E=np.column_stack(((~a&b)&~y,(a&~b)&~y,(~a&b)&y,(a&~b)&y))
    # a and b are correctness indicators rather than direction.
    r=E.sum(axis=0);n=np.array([(~y).sum(),y.sum()])
    effect=lambda r,n:50*((r[...,0]-r[...,1])/n[...,0]+(r[...,2]-r[...,3])/n[...,1])
    _,g=np.unique(t.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    sums=np.stack([np.bincount(g,weights=x,minlength=g.max()+1) for x in [*E.T,~y,y]],axis=1)
    rng=np.random.default_rng(17);z=sums[rng.integers(0,len(sums),size=(999,len(sums)))].sum(axis=1)
    CI=np.quantile(effect(z[:,:4],z[:,4:]),[.025,.975])
    ba=lambda a:50*(a[y].mean()+a[~y].mean())
    return dict(n=len(t),cut=ba(a),arm=ba(b),delta=float(effect(r,n)),CI95=CI.tolist(),repair_harm_by_negative_positive_class=r.tolist(),relative_brier_delta=float(np.mean((q-y)**2-(p-y)**2)))
def main(source,base):
    check(source,'9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8')
    check(base,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
    raw={};prev=0
    with gzip.open(source,'rt') as f:
        for r in csv.DictReader(f):
            v=r['datetime_utc']
            if v>='2022':break
            h=int(datetime.fromisoformat(v).timestamp()); assert h>prev and h%3600==0
            raw[h]=float(r['close']);prev=h
    with np.load(base,allow_pickle=False) as f:t,y,prior,p=(f[k] for k in ('t','y','prior','additive'))
    y=y.astype(bool);o=t-H
    assert np.array_equal(t,np.arange(y0(2017),y0(2022),H))
    X=[]
    for q,r in zip(t,y):
        o=int(q)-H;v=np.array([raw[h] for h in range(o-H-3600,o,3600)])
        assert len(v)==25 and (raw[q-3600]>v[-1])==r
        X.append(feat(np.log(v)))
    X=np.asarray(X)
    assert np.isfinite(X).all() and (abs(X)<=1.00000000001).all()
    logit=lambda x:np.log(x/(1-x))
    z=np.clip(logit(p)-logit(prior),-20,20)
    train=t<y0(2020);a=(p>prior)==y
    out={};saved={}
    for name,x in zip(('oriented','amplitude','terminal','raw_extreme'),X.T):
        b=0.;u=x[train]
        for _ in range(24):
            pr=sig(z[train]+b*u)
            b-=(u@(pr-y[train])+2*b)/((u*u)@(pr*(1-pr))+2)
        q=sig(z+b*x);g=np.where(x!=0,z+b*x>0,p>prior)==y
        saved[name]=(g,q)
        out[name]=dict(beta=float(b),evaluation={})
        for label,j in [('2020',(t>=y0(2020))&(t<y0(2021))),('2021',t>=y0(2021)),('pooled',~train)]:
            out[name]['evaluation'][label]=dict(active=int((x[j]!=0).sum()),**measure(t[j],y[j],a[j],g[j],sig(z[j]),q[j]))
    k=~train;g,q=saved['oriented']
    out['direct']={n:measure(t[k],y[k],b[k],g[k],p[k],q[k]) for n,(b,p) in saved.items() if n!='oriented'}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
