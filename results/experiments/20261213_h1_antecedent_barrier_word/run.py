from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.bracketgeometry_h1 import window

def crossing(b,h):
    z=np.cumsum(b,axis=-1)
    events=(abs(z)>h[...,None])&(h[...,None]>0)
    active=events.any(-1)
    j=events.argmax(-1)
    v=np.take_along_axis(z,j[...,None],-1)[...,0]
    return np.sign(v)*active,np.where(active,j+1,b.shape[-1])
x=np.array([[[3.,-4.,1.]]]); q=np.array([[2.]])
assert crossing(x,q)[0].item()==1 and crossing(x[...,::-1],q)[0].item()==-1
assert crossing(x,q)[1].item()==1 and crossing(x[...,::-1],q)[1].item()==2
x2=x.copy(); x2[...,1:]=10
assert all(np.array_equal(a,b) for a,b in zip(crossing(x,q),crossing(x2,q)))
assert crossing(x,np.zeros_like(q))[0].item()==0
folder=Path('input')
tr.validate_minute_sources(folder,Path('input-manifest.json'))
z,ref=tr.hourly(Path('.'),54)
assert sha256(Path('exotic54/private_predictions.npz').read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
t,y,s,p=(z[k] for k in ('t','y','prior','cut'))
assert len(t)==43800 and t.max()<tr.END
ht,hx=read('M1',folder,60); w,ok=window(ht,hx,t-tr.H1-120)
b=np.log(w[...,3]/w[...,0]); del w,hx
mass=abs(b).sum(-1)
th=mass[:,:-1]/4.
f0=np.c_[b.sum(-1),mass,th]
a,j=crossing(b[:,1:],th);c,k=crossing(b[:,1:,::-1],th)
assert np.allclose(b[:,1:].sum(-1),b[:,1:,::-1].sum(-1),atol=1e-14)
fs=dict(margins=f0,real=np.c_[f0,a,j/10],reverse=np.c_[f0,c,k/10])
ps={n:p.copy() for n in ('cut',*fs)}
dates=tr.month(t); adj=np.zeros(len(t),bool)
for m in np.unique(dates):
    start=int(m.astype('datetime64[s]').astype(int))
    train=ok&(t<start-20*tr.H1); test=ok&(dates==m)
    if train.sum()<720 or not test.any():continue
    for n,f in fs.items():
        ps[n][test]=tr.fit(f,p,y,train,test)
    adj|=test
base=p>s
def stats(v):
    d=v>s
    hit=d==y
    return dict(ba=float(np.mean([hit[y==i].mean() for i in [0,1]])*100),
      brier=float(np.mean((v-y)**2)),repair=int((hit&(base!=y)).sum()),
      harm=int((~hit&(base==y)).sum()))
g=dates.astype(int);_,g=np.unique(g,return_inverse=True)
rng=np.random.default_rng(625); inds=rng.integers(g.max()+1,size=(2500,g.max()+1))
den=np.array([np.bincount(g,weights=y==i)[inds].sum(axis=1) for i in (0,1)])
def interval(u,v):
    delta=((u>s)==y).astype(int)-((v>s)==y)
    x=np.array([np.bincount(g,weights=delta*(y==i))[inds].sum(axis=1) for i in (0,1)])
    return np.quantile(100*(x/den).mean(axis=0),[.025,.975]).tolist()
print(json.dumps(dict(total=len(t),adjusted=int(adj.sum()),manifest=sha256(Path('input-manifest.json').read_bytes()).hexdigest(),
    altered=int(((a!=c)|(j!=k)).any(axis=1)[adj].sum()),
    real_words=int((a[adj]!=0).sum()),rev_words=int((c[adj]!=0).sum()),
    stats={n:stats(v) for n,v in ps.items()},
    vs_cut=interval(ps['real'],p),vs_reverse=interval(ps['real'],ps['reverse']),
    vs_margins=interval(ps['real'],ps['margins'])),sort_keys=True))
