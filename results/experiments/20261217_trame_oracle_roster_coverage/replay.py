"""Oracle diagnostic only: maximize repair coverage under a limited expert roster."""
import hashlib, itertools, json, sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
exclude_constant='--no-constant' in sys.argv[2:]
banks={
 'H1':('exotic115','cut','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'),
 'D1':('daily39','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'),
}
def ba(pred,y): return float((pred[y].mean()+(~pred[~y]).mean())/2)
def date(s):return int(np.datetime64(s,'s').astype(int))
out={}
for horizon,(d,base,digest) in banks.items():
 f=root/d/'private_predictions.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 z=np.load(f); t=z['t']; y=z['y'].astype(bool)
 assert t.min()>=date('2017-01-01') and t.max()<date('2022-01-01')
 assert (np.diff(t)>0).all()
 p=z[base]>z['prior']
 calibration=t<date('2020-01-01'); monitor=~calibration
 cols=[k for k in z.files if k not in ('t','y','prior', base)]
 if exclude_constant:cols.remove('constant')
 repairs={k:(p!=y)&((z[k]>z['prior'])==y) for k in cols}
 result=[]
 threshold=lambda m:float(ba(p[m],y[m]))
 w=np.zeros(len(y))
 for m in (calibration,monitor):
  for lab in (False,True):w[m&(y==lab)]=0.5/int((m&(y==lab)).sum())
 for size in (1,2,3,4,len(cols)):
  best_c=(-1.,()); best_m=(-1.,()); transport=None
  for subset in itertools.combinations(cols,size):
   m=np.logical_or.reduce([repairs[k] for k in subset])
   c=float(w[m&calibration].sum()); v=float(w[m&monitor].sum())
   if c>best_c[0]+1e-12:best_c=(c,subset);transport=v
   if v>best_m[0]+1e-12:best_m=(v,subset)
  result.append(dict(k=size,calibration_roster=best_c[1],calibration_ceiling=threshold(calibration)+best_c[0],monitor_ceiling_fixed_roster=threshold(monitor)+transport,monitor_oracle_roster=best_m[1],monitor_oracle_ceiling=threshold(monitor)+best_m[0]))
 out[horizon]=dict(n=[int(calibration.sum()),int(monitor.sum())],baseline=[threshold(calibration),threshold(monitor)],results=result)
print(json.dumps(out,indent=2))
