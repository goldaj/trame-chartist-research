"""Diagnostic noncausal; all shifts predeclared."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
with np.load(Path(sys.argv[1])) as z:
 h=hashlib.sha256()
 for k in z.files:
  h.update(k.encode());h.update(z[k].tobytes())
 assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 t=z["t"];m=(t>=at(2020))&(t<at(2022))
 y=z["y"][m].astype(bool)
 k=("additive","daily","compass","price","volume","delayed","lean")
 p=np.array([z[a][m]>z["prior"][m] for a in k]).T
assert y.size==731
n=(t[m]<at(2021)).sum();ya,yb=y[:n],y[n:]
A=[np.roll(ya,i) for i in range(7,len(ya)-6,7)]
B=[np.roll(yb,i) for i in range(7,len(yb)-6,7)]
assert len(A)==len(B)==51
pos=int(y.sum());neg=len(y)-pos;den=2*neg*pos
def oracle(Y):
 d=np.zeros((len(Y),6,len(k)),dtype=np.int64)
 ref=np.zeros(len(Y),dtype=np.int64)
 for j,row in enumerate(p):
  rew=(Y[:,j,None]==row)*np.where(Y[:,j],neg,pos)[:,None]
  d[:,1:]=np.maximum(d[:,1:],d[:,:-1].max(axis=2,keepdims=True))
  d+=rew[:,None,:]
  ref+=rew[:,0]
 return d[:,-1].max(axis=1),ref
act,base=oracle(y[None,:])
assert abs(act[0]/den-.603615)<1e-6 and abs(base[0]/den-.5631686963)<1e-9
P,R=oracle(np.stack([np.r_[a,b] for a in A for b in B]))
gain=P-R;actual_gain=int(act[0]-base[0])
stats=lambda x: dict(q=np.quantile(x/den,[.5,.95,.99]).tolist(),maximum=float(x.max()/den))
print(json.dumps(dict(rotations=len(P),actual_oracle=float(act[0]/den),actual_base=float(base[0]/den),actual_gain=actual_gain/den,
 placebo=stats(P),placebo_gain=stats(gain),null_ge_actual_score=int((P>=act[0]).sum()),
 null_ge_actual_gain=int((gain>=actual_gain).sum()),null_ge_60=int((5*P>=3*den).sum())),indent=2))
