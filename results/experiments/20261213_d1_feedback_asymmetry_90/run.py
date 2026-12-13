import json
from hashlib import sha256
from pathlib import Path
import numpy as np
f=Path('daily39/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(f) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and (np.diff(t)==86400).all() and t.max()<int(np.datetime64('2022','s').astype(int))
assert (t%86400==0).all()
def predict(t,y,p,q):
    b=q>p;rx=y-q
    qq=dict(twin=q,global_feedback=q.copy(),asym=q.copy(),opposite=q.copy())
    for i in range(len(t)):
        end=np.searchsorted(t,t[i]-86400,side='left')
        if end<90:continue
        ix=np.arange(end-90,end)
        assert t[ix[-1]]<t[i]-86400 and t[ix[-1]+1]==t[i]-86400
        mean=rx[ix].mean()
        pos=b[ix]==b[i]
        qq['global_feedback'][i]+=mean*.5
        for k,m in [('asym',pos),('opposite',~pos)]:
            v=(rx[ix][m].sum()+30*mean)/(m.sum()+30)
            qq[k][i]+=v*.5
    return {k:np.clip(v,0,1) for k,v in qq.items()}
q0=predict(t,y,p,q)
for at in [91,200,700,1100,1500]:
    z=y.copy();z[at-1:]=1-z[at-1:]
    tr=predict(t,y,p,q); change=predict(t,z,p,q)
    assert all(tr[k][at]==change[k][at] for k in q0)
yd=y.astype(bool); ds={k:a>p for k,a in q0.items()}
ids=np.arange(len(t));year=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
def ba(q,i=ids):
    a=yd[i];b=q[i]
    return (b[a].mean()+(~b[~a]).mean())/2
bad=ds['twin']!=yd
blocks=[]
for k in np.unique(year):
    i=ids[year==k]
    blocks.append([i[j:j+14] for j in range(0,len(i),14)])
rng=np.random.default_rng(20261213);out=[]
for _ in range(1500):
    i=np.concatenate([b[j] for b in blocks for j in rng.integers(len(b),size=len(b))])
    out.append([ba(ds['asym'],i)-ba(ds[k],i) for k in ('twin','global_feedback','opposite')])
print(json.dumps(dict(n=len(t),warmup=91,
   ba={k:ba(a) for k,a in ds.items()}, brier={k:float(np.mean((v-y)**2)) for k,v in q0.items()},
   by_year={int(k):{n:ba(v,ids[year==k]) for n,v in ds.items()} for k in np.unique(year)},
   repairs_harms={k:[int((bad&(v==yd)).sum()),int(((~bad)&(v!=yd)).sum())] for k,v in ds.items()},
   ci=np.quantile(out,[.025,.975],axis=0).T.tolist()),indent=2))
