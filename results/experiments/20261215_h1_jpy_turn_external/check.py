from pathlib import Path
import sys
import hashlib,json,numpy as np
from scipy.special import expit,logit
# Reuse the pinned WORLD reader, not its deliberately wrong clock arm.
src=Path(sys.argv[3]).read_text()
assert '\nout={}' in src
exec(compile(src.split('\nout={}',1)[0],sys.argv[3],'exec'))
b=Path(sys.argv[2]); assert hashlib.sha256(b.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(b); o=j['t']-3600
assert len(o)==43800 and np.all(o%3600==0) and max(o)<1640995200-3600
def token(w):
    if w is None or w[0][0]*w[0][1]!=-1:return 0
    return w[0][1]
def forward(t,y,prior,pred,arms):
    g=((t+3*86400)//604800)
    _,g=np.unique(g,return_inverse=True)
    wt=np.where(y,.5/sum(y),.5/sum(~y))
    den=np.stack([np.bincount(g,weights=y),np.bincount(g,weights=~y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    hit=(pred>prior)==y
    out={}
    for name,tok in arms.items():
        flip=(tok!=0)&((tok>0)!=(pred>prior))&(pred!=prior)
        p=pred.copy()
        p[flip]=expit(2*logit(prior[flip])-logit(np.clip(p[flip],1e-10,1-1e-10)))
        ok=(p>prior)==y
        assert np.all((ok!=hit)==flip)
        d=ok.astype(int)-hit.astype(int)
        num=np.stack([np.bincount(g,weights=d*y),np.bincount(g,weights=d*~y)],axis=1)
        out[name]=dict(ba=float(wt@ok),brier=float(np.mean((p-y)**2)),fix=int(sum(ok&~hit)),harm=int(sum(~ok&hit)),
                       pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    return dict(n=len(t),blocks=len(den),arms=out)
out={}
for yr in (2020,2021):
    f,_,_=load(yr)
    a=int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp());z=int(datetime(yr+1,1,1,tzinfo=timezone.utc).timestamp())
    cohort=(o>=a)&(o<z);t=o[cohort]
    start=a+10800
    s=[word(f,int(x)) if x>=start else None for x in t]
    l=[word(f,int(x)-3600) if x>=start else None for x in t]
    initially=next(x for x,w in zip(t,s) if w)
    k=word(f,int(initially))
    fixture={x:f[x] for x in range(int(initially)-121*60,int(initially)-60,60)}
    fixture[int(initially)-60]=(1e20,int(initially))
    fixture[int(initially)]=(1e30,int(initially)+60)
    assert word(fixture,int(initially))==k
    assert all(w is None or w[1]<=x-60 for x,w in zip(t,s))
    common=np.array([v is not None and w is not None for v,w in zip(s,l)])
    vals=(t,j['y'][cohort].astype(bool),j['prior'][cohort],j['cut'][cohort])
    arms={n:np.array(v) for n,v in [('CUT',np.zeros(len(t))),('turn',list(map(token,s))),('lag',list(map(token,l)))]}
    out[yr]=dict(qualified=sum(v is not None for v in s),turns=int(sum(arms['turn']!=0)),
       full=forward(*vals,{k:arms[k] for k in ('CUT','turn')}),
       paired=forward(*(v[common] for v in vals),{k:v[common] for k,v in arms.items()}))
print(json.dumps(out,indent=2))
