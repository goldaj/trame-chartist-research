import sys,json,hashlib
from pathlib import Path
src,*args=sys.argv[1:]
data=Path(src).read_bytes()
assert hashlib.sha256(data).hexdigest()=='ba18be99652ccf633f8788cf48cd11b863c9fba7d7f6c46739b6f9f2619a92db'
sys.argv=[src,*args]
needle=b'M=Path(m2).read_bytes()'
assert data.count(needle)==1
exec(compile(data.split(needle)[0],src,'exec'))
A=np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+[m&(W['pred']['joint']!=b),m&(T['stash']['long']['position']!=b),m&(D['stash']['long']['dislocation']!=b),f,m&(new!=b)])
labels=['BIT_long','KRA_long','BIT_near','WORLD','position','dislocation','FIFO','ADS']
from scipy.special import betaincinv
d=86400;t=o+d;test=m&(o>=1625097600);eligible=test&A.any(0)
wk=np.where(y,50/sum(test&y),50/sum(test&~y));g=np.where(e,wk,-wk);baseline=float(wk[test&~e].sum())
out={}
for nam,cond,lag,qlo in [('mean_cond',True,0,False),('lower_cond',True,0,True),('mean_plain',False,0,False),('lag14',True,14,False)]:
 flip=np.zeros(len(y),bool);ready=np.zeros(len(y),bool)
 for j in np.flatnonzero(eligible):
  cut=o[j]-lag*d
  s0=m&(t>=cut-45*d)&(t<cut)
  if cond:s0&=b==b[j]
  assert not np.any(s0&(t>=o[j]))
  hit=A[:,s0]@e[s0].astype(int)
  n=A[:,s0].sum(1)
  e0=(n>=5)&A[:,j];ready[j]=e0.any()
  z=betaincinv(hit+2,n-hit+2,.10) if qlo else (hit+2)/(n+4)
  flip[j]=np.any(e0&(z>.50))
 groups=[]
 for mo in np.unique(P['month'][eligible]):
  for v in (0,1):
   ix=np.flatnonzero(ready&(P['month']==mo)&(b==v));k=int(sum(flip[ix]))
   if k:groups.append((ix,k))
 assert sum(k for _,k in groups)==int(sum(flip))
 rng=np.random.default_rng(17)
 null=np.asarray([baseline+sum(g[rng.choice(ix,k,replace=False)].sum() for ix,k in groups) for _ in range(4096)])
 val=baseline+float(g[flip].sum())
 out[nam]=dict(ba=val,ready=int(sum(ready)),r=int(sum(flip&e)),h=int(sum(flip&~e)),pctl=np.quantile(null,[.05,.5,.95]).tolist(),upper_tail=float(np.mean(null>=val-1e-10)))
print(json.dumps(dict(test=int(sum(test)),eligible=int(sum(eligible)),base=baseline,out=out)))
