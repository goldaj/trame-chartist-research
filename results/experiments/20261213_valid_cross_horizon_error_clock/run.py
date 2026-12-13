import json
from hashlib import sha256
from pathlib import Path
import numpy as np
H=3600; END=1640995200

p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t,y,p,q=[z[k] for k in ('t','y','prior','additive')]
D=86400
assert len(t)==1826 and (np.diff(t)==D).all() and (t%D==0).all() and t.max()<END
f=Path('exotic54/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(f) as a:ht,hy,hq,hp=[a[k] for k in ('t','y','cut','prior')]
assert len(ht)==43800 and ht.max()<END
def gather(end,signal):
    want=end[:,None]-H*np.arange(23,-1,-1)
    i=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    assert (want[:,-1]==end).all()
    return signal[i],(ht[i]==want).all(1)
errh=(hq>hp)!=hy
errd=(q>p)!=y
cols=[];ok=np.ones(len(t),bool)
for end in (t,t-D-H,t-2*D-H):
    assert (end<=t).all()
    z,k=gather(end,errh); cols.append(z.mean(1));ok&=k
assert ok.sum()>1700
M,k=np.unique((t[ok]-D).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
e=errd[ok].astype(float)
rng=np.random.default_rng(20261213)
pick=rng.integers(len(M),size=(2000,len(M)))
def stat(a,b):
    return float(np.corrcoef(a,b)[0,1])
out={}
for name,x in zip(('same','past','older'),cols):
    x=x[ok]; tab=np.array([np.bincount(k,weights=v) for v in (np.ones(len(e)),x,e,x*x,e*e,x*e)])
    n,sx,sy,ssx,ssy,sxy=tab[:,pick].sum(axis=2)
    rpt=(sxy-sx*sy/n)/np.sqrt((ssx-sx*sx/n)*(ssy-sy*sy/n))
    out[name]=dict(r=stat(x,e),by_y=[stat(x[y[ok]==j],e[y[ok]==j]) for j in (0,1)],CI=np.quantile(rpt,[.025,.975]).tolist())
print(json.dumps({"N":int(ok.sum()),"months":len(M),"results":out}))

