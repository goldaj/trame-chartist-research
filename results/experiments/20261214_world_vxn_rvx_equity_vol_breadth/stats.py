import csv,hashlib,json,sys
from pathlib import Path
import numpy as np
Q=Path(sys.argv[1]);X={};H={}
for m in ('VIX','VXN','RVX'):
 f=(Q if m!='VIX' else Path(sys.argv[2]))/(m+'_2017_2021.csv')
 H[m]=hashlib.sha256(f.read_bytes()).hexdigest()
 with f.open() as z:X[m]={d:float(v) for d,v in csv.reader(z)}
 assert max(X[m])<'2022-01-01' and min(X[m])>='2017-01-01'
d=sorted(set.intersection(*(set(x) for x in X.values())))
r={m:np.diff(np.log([v[i] for i in d])) for m,v in X.items()};y=np.array(d[1:])
stats={}
for j in ('VXN','RVX'):
 a,b=np.polyfit(r['VIX'][y<'2020'],r[j][y<'2020'],1)
 resid=r[j]-r['VIX']*a-b
 stats[j]=dict(corr=float(np.corrcoef(r['VIX'],r[j])[0,1]),opp=int(sum(r['VIX']*r[j]<0)),beta=a,resid=resid)
w=stats['VXN'].pop('resid');z=stats['RVX'].pop('resid')
print(json.dumps(dict(n=len(d),n_diff=len(y),support={m:len(s) for m,s in X.items()},hashes=H,stats=stats,
 residual_correlation={str(k):float(np.corrcoef(w[np.char.startswith(y,str(k))],z[np.char.startswith(y,str(k))])[0,1]) for k in range(2017,2022)},
 residual_opposite=int(sum(w*z<0)))))
