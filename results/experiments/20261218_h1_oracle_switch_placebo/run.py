"""Noncausal H1 placebo with fixed exact switch budget."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(f) as z:
 t=z["t"];m=(t>=at(2020))&(t<at(2022))
 y=z["y"][m].astype(bool)
 k=("cut","hour","whole","min1","min5","only_shape","only_h1","min15")
 p=np.array([z[a][m]>z["prior"][m] for a in k]).T
assert y.size==17520
n=int((t[m]<at(2021)).sum());A,B=y[:n],y[n:]
pos=int(y.sum());neg=len(y)-pos;den=2*neg*pos
def oracle(Y):
 d=np.zeros((len(Y),123,len(k)),dtype=np.int32)
 ref=np.zeros(len(Y),dtype=np.int32)
 for j,row in enumerate(p):
  rew=(Y[:,j,None]==row)*np.where(Y[:,j],np.int32(neg),np.int32(pos))[:,None]
  d[:,1:]=np.maximum(d[:,1:],d[:,:-1].max(axis=2,keepdims=True))
  d+=rew[:,None,:]
  ref+=rew[:,0]
 return d[:,-1].max(axis=1).astype(np.int64),ref.astype(np.int64)
act,base=oracle(y[None,:])
assert abs(act[0]/den-.600176)<1e-6 and abs(base[0]/den-.5530795133)<1e-9
R=np.stack([np.r_[np.roll(A,168*i),np.roll(B,168*i)] for i in range(1,52)])
walk=[oracle(R[i:i+9]) for i in range(0,len(R),9)]
P,U=(np.concatenate([x[b] for x in walk]) for b in (0,1))
gain=P-U;actual_gain=int(act[0]-base[0])
stats=lambda x: dict(q=np.quantile(x/den,[.5,.95,.99]).tolist(),maximum=float(x.max()/den))
print(json.dumps(dict(rotations=len(P),missing_intervals=sorted(set(np.diff(t[m]).tolist())),actual_oracle=float(act[0]/den),actual_base=float(base[0]/den),actual_gain=actual_gain/den,
 placebo=stats(P),placebo_gain=stats(gain),null_ge_actual_score=int((P>=act[0]).sum()),
 null_ge_actual_gain=int((gain>=actual_gain).sum()),null_ge_60=int((5*P>=3*den).sum())),indent=2))
