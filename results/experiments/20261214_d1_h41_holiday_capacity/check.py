import sys,json,hashlib
import numpy as np
from pathlib import Path
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f); t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
o=t-86400;y=z['y'].astype(bool); base=z['additive']>z['prior']
D=np.array([['2017-11-24','2017-11-23'],['2018-11-23','2018-11-22'],['2019-11-29','2019-11-28'],['2020-12-28','2020-12-24'],['2020-11-27','2020-11-26'],['2021-11-26','2021-11-25'],['2021-12-23','2021-12-23']],dtype='datetime64[D]').astype('datetime64[s]').astype(int)+86400
jul=np.datetime64('2019-07-07','s').astype(int)
w=np.where(y,.5/sum(y),.5/sum(~y));out={};err=(y!=base)
for H in [1,3]:
 def mask(S):return np.any((o[:,None]>=S)&(o[:,None]<S+H*86400),axis=1)
 t0,t1,t2,j=mask(D[:,0]),mask(D[:,0]+86400),mask(D[:,1]),mask(np.r_[D[:,0],jul])
 row=lambda v:dict(n=int(v.sum()),positive=int(sum(v&y)),errors=[int(sum(v&err&(y==c))) for c in [0,1]],oracle=float(100*np.sum(w*(~err|(err&v)))))
 out[H]=dict(verified=row(t0),late=row(t1),thursday=row(t2),with_date_only=row(j),calendar_only=int(sum(t2&~t0)),verified_only=int(sum(t0&~t2)),early_error_count=int(sum(t2&~t0&err)))
print(json.dumps(dict(n=len(o),base=100*sum(w*(y==base)),out=out)))
