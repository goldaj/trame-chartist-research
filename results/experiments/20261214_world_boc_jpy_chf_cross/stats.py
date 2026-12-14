import csv,math,sys,json,hashlib
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]); rows=[];names=('FXCHFCAD','FXJPYCAD','FXUSDCAD');miss=0
with p.open() as f:
 for h in f:
  if h.startswith('"date"'):break
 else:raise ValueError('Valet date header missing')
 for r in csv.DictReader(f,fieldnames=('d',*names)):
  if not r['d']:continue
  assert '2017-05-01'<=r['d']<'2022-01-01'
  if any(not r[k] for k in names):miss+=1;continue
  values=[float(r[k]) for k in names];assert min(values)>0
  rows.append((r['d'],*values))
date=np.array([v[0] for v in rows]);same=np.array([v[1:] for v in rows]);assert (date[1:]>date[:-1]).all()
d=np.diff(np.log(same),axis=0)
a=d[:,0]-d[:,2];b=d[:,1]-d[:,2];x=b-a
assert np.allclose(x,np.diff(np.log(same[:,1]/same[:,0])),atol=1e-14)
stats={}
for y in range(2017,2022):
 g=np.char.startswith(date[1:],str(y))
 stats[str(y)]=dict(n=int(g.sum()),legs_corr=float(np.corrcoef(a[g],b[g])[0,1]),opposite=int(sum(g&(a*b<0))),cross_in_bps_rms=float(np.sqrt(np.mean(np.square(x[g])))*10000))
print(json.dumps(dict(n=len(rows),start=date[0],end=date[-1],sha256=hashlib.sha256(p.read_bytes()).hexdigest(),miss=miss,legs_corr=float(np.corrcoef(a,b)[0,1]),opposite=int(sum(a*b<0)),years=stats)))
