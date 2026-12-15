from pathlib import Path
from hashlib import sha256
import json,numpy as np
PINS={'H1':('exotic54/private_predictions.npz','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','cut'),
      'D1':('daily39/private_predictions.npz','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','additive')}
RNG=np.random.default_rng(20261215)
def load(p,pin,name):
 assert sha256(Path(p).read_bytes()).hexdigest()==pin
 with np.load(p) as z:
  t=z['t']
  assert (t<1640995200).all() and (np.diff(t)>0).all()
  m=t>=1483228800
  y,q,p=[z[k][m] for k in ('y',name,'prior')]
 return t[m].astype('datetime64[s]').astype('datetime64[M]'),y.astype(bool),q>p
def ba(C):
 assert (C[...,:2]>0).all()
 return 50*(C[...,2:]/C[...,:2]).sum(-1)
out={}
for hor,fn in PINS.items():
 t,y,d=load(*fn); b=y==d
 vals=np.c_[y,~y,b&y,b&~y].astype(int)
 groups=np.unique(t);assert len(groups)==60
 M=np.asarray([vals[t==x].sum(0) for x in groups])
 A=M.reshape(20,3,4).sum(1)
 for z in (M,A):np.testing.assert_array_equal(z.sum(0),vals.sum(0))
 ref=float(ba(vals.sum(0)));o={}
 for k in (6,12,24,60):
  stats={}
  for n,a,j in [('month',M,k),('quarter',A,k//3)]:
   ix=RNG.integers(len(a),size=(10000,j));U=a[ix].sum(1);scores=ba(U);q=float(np.quantile(scores,.05))
   stats[n]=dict(n_blocks=j,p05=q,median=float(np.median(scores)),gap=ref-q,illustrative_needed=60+ref-q,all_draws_both_classes=bool((U[:,:2]>0).all()))
  o[str(k)]=stats
 out[hor]=dict(n=len(t),balanced=ref,months=len(M),quarters=len(A),span=o)
print(json.dumps(out,indent=2))
