"""Fixed prediction multiple-selection placebo, no model fit."""
import hashlib
import json
import sys
import numpy as np
from pathlib import Path
root=Path(sys.argv[1])
spec=[
 ("H1","exotic115", "cut", ("hour","whole","min1","min5","only_shape","only_h1","min15"),48,17520),
 ("D1","daily39","additive",("daily","compass","price","volume","delayed","lean"),7,731),
]
at=lambda year:int(np.datetime64(f"{year}-01-01","s").astype(int))
out={}
for name,folder,base,alts,step,n in spec:
 file=root/folder/"private_predictions.npz"
 if name=="H1":
  assert hashlib.sha256(file.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
 with np.load(file) as z:
  if name=="D1":
   h=hashlib.sha256()
   for k in z.files:
    h.update(k.encode());h.update(z[k].tobytes())
   assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
  t=z["t"]; keep=(t>=at(2020))&(t<at(2022))
  y=z["y"][keep]; t=t[keep]; prior=z["prior"][keep]
  keys=(base,*alts)
  p=np.stack([z[k][keep]>prior for k in keys]).astype(np.float64)
 assert len(y)==n and (t<at(2022)).all()
 coeff=np.where(y,.5/y.sum(),-.5/(~y).sum())
 real=.5+p@coeff
 yt=y[t<at(2021)]; yr=y[t>=at(2021)]
 def split_scores(ys,ps):
  return np.stack([ps@np.roll(np.where(ys,.5/y.sum(),-.5/(~y).sum()),i)
    for i in range(step,len(ys)-step+1,step)])
 a=split_scores(yt,p[:,:len(yt)])
 b=split_scores(yr,p[:,len(yt):])
 null=(.5+a[:,None,:]+b[None,:,:]).reshape(-1,len(keys))
 mx=null.max(1);lift=mx-null[:,0]
 q=lambda x:np.quantile(x,[.50,.95,.99]).tolist()
 out[name]=dict(rows=len(y),rotations=len(null),shifts=[len(a),len(b)],actual=dict(zip(keys,real)),
  real_lift=float(real.max()-real[0]),best_null_quantiles=q(mx),best_null_lift_quantiles=q(lift),
  null_ge_60=int((mx>=.6).sum()),max_null=float(mx.max()))
print(json.dumps(out,indent=2))
