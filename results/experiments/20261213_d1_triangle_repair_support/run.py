from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.triangleecho_h1_864 import tape
from research.token_grammar import triscope as tr
P=Path('daily39/private_predictions.npz')
assert sha256(P.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(P) as z:t=z['t']
assert len(t)==1826 and t.max()<int(np.datetime64('2022','s').astype(int))
D=86400;H=3600
want=t[:,None]-D-2*H-H*np.arange(24,-1,-1)
past=want-D
def gather(series,w):
    return np.array([[series.get(int(k),np.nan) for k in row] for row in w])
v={'BTCUSDT':None,'ETHBTC':None,'ETHUSDT':None}
states={};lags={};inputs={}
for name in v:
    val,pins,nrej=tape(Path('.'),name)
    states[name]=gather(val,want)
    lags[name]=gather(val,past)
    inputs[name]=dict(months=sorted(pins),unique_hours=len(val),rejected=nrej)
x0=np.isfinite(np.concatenate([*states.values()],axis=1)).all(1)
good=x0&np.isfinite(np.concatenate([*lags.values()],axis=1)).all(1)
a,b=map(lambda s:int(np.datetime64(s,'s').astype(int)),('2020','2021'))
fit=good&(t>=a)&(t<b-20*D)
ev=good&(t>=b)
out=dict(train=int(fit.sum()),eval=int(ev.sum()),current_train=int(np.sum(x0&(t>=a)&(t<b-20*D))),current_eval=int(np.sum(x0&(t>=b))),inputs=inputs)
out['fits']=bool(fit.sum()>=90 and ev.sum()>=180)
if out['fits']:
    with np.load(P) as z:y,p0,ref=(z[k] for k in ('y','prior','additive'))
    def encode(current,lag):
        e,x,h=(current[k] for k in ('ETHUSDT','ETHBTC','BTCUSDT'))
        w=1e4*(e-x-h)
        med=(np.median(w[:,:12],axis=1),np.median(w[:,13:],axis=1))
        dl=1e4*((lag['ETHUSDT']-lag['ETHBTC']-lag['BTCUSDT'])[:,-1]-(lag['ETHUSDT']-lag['ETHBTC']-lag['BTCUSDT'])[:,0])
        margins=np.c_[sum(med)*.5,np.quantile(w,.75,axis=1)-np.quantile(w,.25,axis=1),w[:,-1]-w[:,0],dl]
        return dict(margins=margins,real=np.c_[margins,med[1]-med[0]],reverse=np.c_[margins,med[0]-med[1]])
    x=encode({k:x[good] for k,x in states.items()},{k:x[good] for k,x in lags.items()})
    F=fit[good];G=ev[good]
    T=t[good];Y=y[good];Q=ref[good];S=p0[good]
    assert T[F].max()+20*D<T[G].min()
    vals={'twin':Q[G]}
    for k,f in x.items():vals[k]=tr.fit(f,Q,Y,F,G)
    z=Q[G]>S[G]; yy=Y[G]
    def score(p):
        c=p>S[G];s=c!=z
        return dict(ba=100*np.mean([np.mean((c[yy==k]==yy[yy==k])) for k in (0,1)]),
          brier=float(np.mean((p-yy)**2)),flips=int(s.sum()))
    out['scores']={k:score(v) for k,v in vals.items()}
    out['orientation_equivalent']=bool(np.allclose(vals['real'],vals['reverse'],atol=1e-14,rtol=0))
print(json.dumps(out,sort_keys=True))
