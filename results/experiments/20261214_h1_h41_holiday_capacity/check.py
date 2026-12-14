import sys,json,hashlib,datetime
import numpy as np
from pathlib import Path
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f); t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-3600;y=z['y'].astype(bool);cut=z['cut']>z['prior']
D=np.array([['2017-11-24','2017-11-23'],['2018-11-23','2018-11-22'],['2019-11-29','2019-11-28'],['2020-12-28','2020-12-24'],['2021-11-26','2021-11-25'],['2021-12-23','2021-12-23']],dtype='datetime64[D]').astype('datetime64[s]').astype(int)+22*3600
w=np.where(y,.5/sum(y),.5/sum(~y));out={}
for H in [6,24]:
 def mask(S):return np.any((o[:,None]>=S)&(o[:,None]<S+H*3600),axis=1)
 err=y!=cut
 t0,t1,t2=mask(D[:,0]),mask(D[:,0]+3600),mask(D[:,1])
 row=lambda v:dict(n=int(v.sum()),positive=int(sum(v&y)),errors=[int(sum(v&err&(y==c))) for c in [0,1]],oracle=float(100*np.sum(w*(~err|(err&v)))))
 out[H]=dict(verified=row(t0),late=row(t1),thursday=row(t2),calendar_only=int(sum(t2&~t0)),verified_only=int(sum(t0&~t2)),backdated=int(sum(t2&~t0)),early_error_count=int(sum(t2&~t0&err)))
print(json.dumps(dict(n=len(o),base=100*sum(w*(y==cut)),out=out)))
