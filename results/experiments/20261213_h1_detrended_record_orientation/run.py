from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np
import hashlib,sys,json
H=3600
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
    _,g=np.unique((t-4*24*H)//(168*H),return_inverse=True)
    sums=np.stack([np.bincount(g,weights=x,minlength=g.max()+1) for x in [*E.T,~y,y]],axis=1)
    rng=np.random.default_rng(17);z=sums[rng.integers(0,len(sums),size=(999,len(sums)))].sum(axis=1)
    CI=np.quantile(effect(z[:,:4],z[:,4:]),[.025,.975])
    ba=lambda a:50*(a[y].mean()+a[~y].mean())
    return dict(n=len(t),cut=ba(a),arm=ba(b),delta=float(effect(r,n)),CI95=CI.tolist(),repair_harm_by_negative_positive_class=r.tolist(),relative_brier_delta=float(np.mean((q-y)**2-(p-y)**2)))
def build(hour,rows):
    if len(rows)!=60:return None
    assert [r[0] for r in rows]==list(range(hour,hour+H,60))
    return feat(np.log([rows[0][1]]+[rows[k][2] for k in range(4,60,5)]))
assert build(0,[(i*60,1.,1.) for i in range(59)]) is None
assert build(0,[(i*60,1.,1.) for i in range(60)])==[0.]*4
def main(directory,base):
    import itertools
    hashes={2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
      2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
    check(base,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
    raw={}
    for year,hsh in hashes.items():
        source=Path(directory)/f'BTCUSD_bitstamp_1min_{year}.csv.gz';check(source,hsh)
        prev=0
        with gzip.open(source,'rt') as f:
            def rows():
                nonlocal prev
                for r in csv.DictReader(f):
                    t=int(datetime.fromisoformat(r['datetime_utc']).timestamp())
                    assert t%60==0 and t>prev and y0(year)<=t<y0(year+1)
                    prev=t
                    yield (t,float(r['open']),float(r['close']))
            for h,it in itertools.groupby(rows(),key=lambda z:z[0]//H*H):
                x=build(h,list(it))
                if x is not None:raw[h+H]=x # availability at close
    with np.load(base,allow_pickle=False) as f:t,y,prior,p=(f[k] for k in ('t','y','prior','cut'))
    assert t.max()<y0(2022) and (t%H==0).all() and (np.diff(t)>0).all()
    common=np.isin(t-H,list(raw)) & ((t<y0(2018))|(t>=y0(2020)))
    t,y,prior,p=(u[common] for u in (t,y,prior,p));y=y.astype(bool)
    X=np.asarray([raw[q-H] for q in t])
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
