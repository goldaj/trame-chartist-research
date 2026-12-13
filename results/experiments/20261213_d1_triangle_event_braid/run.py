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

assert out['train']==330 and out['eval']==318
def braid(a,b):
    k=(a[:,2:24]*a[:,1:23]<0)
    n=k.sum(1)
    return n,(k*b[:,3:25]).sum(1)/np.maximum(n,1),(k*b[:,1:23]).sum(1)/np.maximum(n,1)
a0=np.ones((1,25));a0[:,2:]=-1
b0=np.full((1,25),-1.);b0[:,3]=1
n,r,w=braid(a0,b0);assert n[0]==1 and r[0]==1 and w[0]==-1
e,x,h=(states[k][good] for k in ('ETHUSDT','ETHBTC','BTCUSDT'))
w=np.round(e-x-h,12)
hs=np.c_[np.zeros(len(h)),np.sign(np.round(np.diff(h,axis=1),12))]
count,real,early=braid(np.sign(w),hs)
F=fit[good];G=ev[good]
margins=np.c_[count/22,1e4*w.mean(1),1e4*np.diff(np.quantile(w,[.25,.75],axis=1),axis=0)[0],hs[:,1:].mean(1)]
Z=np.c_[np.ones(len(w)),margins,early]
reg=np.linalg.lstsq(Z[F],real[F],rcond=None)[0]
loss=float(np.max(np.abs(real[F]-Z[F]@reg)))
assert loss>1e-8
out['nonalias_train_max_error']=loss
out['structure']={name:dict(n=int(k.sum()),supported=int((k&(count>0)).sum()),
 flip_count=int(np.sum(count[k])),changed=int(np.sum(real[k]!=early[k]))) for name,k in [('train',F),('test',G)]}
with np.load(P) as z:y,p0,ref=(z[k][good] for k in ('y','prior','additive'))
t1=t[good]
assert t1[F].max()+20*D<t1[G].min()
arms={'twin':ref[G]}
for n,xx in [('margins',margins),('later',np.c_[margins,real]),('earlier',np.c_[margins,early])]:
    arms[n]=tr.fit(xx,ref,y,F,G)
z=ref[G]>p0[G];yy=y[G]
def score(p):
    c=p>p0[G];s=c!=z
    return dict(ba=100*np.mean([np.mean((c[yy==k]==yy[yy==k])) for k in (0,1)]),
      brier=float(np.mean((p-yy)**2)),flips=int(s.sum()),repair=int(np.sum(s&(c==yy))),harm=int(np.sum(s&(c!=yy))))
_,g=np.unique(t1[G].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rnd=np.random.default_rng(20261213)
j=rnd.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=yy==i)[j].sum(axis=1) for i in (0,1)])
def ci(a,b):
    d=((a>p0[G])==yy).astype(int)-((b>p0[G])==yy).astype(int)
    num=np.array([np.bincount(g,weights=d*(yy==i))[j].sum(axis=1) for i in (0,1)])
    return np.quantile(100*(num/den).mean(0),[.025,.975]).tolist()
print(json.dumps(dict(metrics={k:score(v) for k,v in arms.items()},
    contrasts={k:ci(arms['later'],v) for k,v in arms.items() if k!='later'},
    structure=out['structure'],nonalias=loss),sort_keys=True))
