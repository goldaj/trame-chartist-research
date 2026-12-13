from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
EPS=1e-12
def s(x):return np.where(abs(x)>EPS,np.sign(x),0).astype(np.int8)
def close(w):
    f=np.zeros(w.shape,dtype=bool)
    for n in range(1,w.shape[1]):
        f[:,n]=(w[:,n]==w[:,n-1])&~f[:,n-1]&(w[:,n]!=9)
    return f
assert close(np.array([[0,0,0,9,9,1,1,1,1]])).tolist()==[[False,True,False,False,False,False,True,False,True]]
p=Path('exotic54/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(p) as n:t,y,prior,base=[n[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<tr.END
folder=Path('input')
tr.validate_minute_sources(folder,Path('input-manifest.json'))
ht,hx=read('M1',folder,60)
marks=t-tr.H1-120-60*np.arange(60,-1,-1)[:,None]
i=np.minimum(np.searchsorted(ht,marks.T),len(ht)-1)
ok=(ht[i]==marks.T).all(1)
open_=hx[i[:,1:],0];cl=hx[i,3]
b=np.log(cl[:,1:]/open_).reshape(-1,12,5).sum(-1)
g=np.log(open_/cl[:,:-1]).reshape(-1,12,5)
v=np.log(cl[:,5::5]/cl[:,:-1:5])
assert np.max(abs((b+g.sum(-1)-v)[ok]))<EPS
w=s(b)*s(v)
f=close(w)
ix=np.searchsorted(t,t-tr.H1)
prev=(t[ix]==t-tr.H1)&ok[ix]
lag=f[ix]; ok&=prev
margin=np.c_[1e4*b,1e4*g[:,:,0],1e4*g[:,:,1:].sum(-1),w]
fs=dict(margins=margin,real=np.c_[margin,f,f*w],lag=np.c_[margin,lag,lag*w])
pr={k:base.copy() for k in ('cut',*fs)}
dates=tr.month(t); adj=np.zeros(len(t),bool)
for m in np.unique(dates):
    start=int(m.astype('datetime64[s]').astype(int))
    a=ok&(t<start-20*tr.H1); q=ok&(dates==m)
    if a.sum()<720 or not q.any():continue
    for k,x in fs.items():pr[k][q]=tr.fit(x,base,y,a,q)
    adj|=q
z=base>prior
def score(p):
    d=p>prior
    hit=d==y
    return dict(ba=float(np.mean([hit[y==i].mean() for i in [0,1]])*100),
      brier=float(np.mean((p-y)**2)),repair=int((hit&(z!=y)).sum()),
      harm=int((~hit&(z==y)).sum()))
_,g=np.unique(dates,return_inverse=True)
rng=np.random.default_rng(435); inds=rng.integers(g.max()+1,size=(2500,g.max()+1))
den=np.array([np.bincount(g,weights=y==i)[inds].sum(axis=1) for i in (0,1)])
def interval(u,v):
    delta=((u>prior)==y).astype(int)-((v>prior)==y)
    x=np.array([np.bincount(g,weights=delta*(y==i))[inds].sum(axis=1) for i in (0,1)])
    return np.quantile(100*(x/den).mean(axis=0),[.025,.975]).tolist()
print(json.dumps(dict(total=len(t),adjusted=int(adj.sum()),real_term=int(f[adj].sum()),lag_term=int(lag[adj].sum()),
    real_win=int(f[adj].any(1).sum()),lag_win=int(lag[adj].any(1).sum()),
    real_lag_flip=int(np.sum((pr['real']>prior)!=(pr['lag']>prior))),
    stats={k:score(v) for k,v in pr.items()},
    ci={k:interval(pr['real'],pr[k]) for k in ('cut','lag','margins')}),sort_keys=True))
