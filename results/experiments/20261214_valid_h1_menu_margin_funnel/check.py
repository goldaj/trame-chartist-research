import sys,json,hashlib
from pathlib import Path
import numpy as np
W,R,H,K,P=sys.argv[1:]
def run(file,h,argv,is_phase):
 data=Path(file).read_bytes();assert hashlib.sha256(data).hexdigest()==h
 x=data.decode()
 if is_phase:
  needle=" out[name]={'train':int(sum(w))}"
  x=x.replace(needle," stash[name]=(probs['phase']>s).copy()\n"+needle)
 else:
  needle=" out[name]={'train':int(sum(tr))}"
  x=x.replace(needle," stash[name]=q.copy()\n"+needle)
 assert x.count('stash[name]')==1
 sys.argv=[file,*argv];ctx={'stash':{},'print':lambda *_:None}
 exec(compile(x,file,'exec'),ctx)
 return ctx
a=run(W,'d775f8ecc1913cf5752a804170968544afcf6c003a6c9660ba7fe97dc0bb2d10',[K,P],False)
b=run(R,'4c011bc4ef7568081df0dffc9b42db6b01996596a892e0fa7edaf9399c0596fc',[K,P],False)
c=run(H,'87b34e4b086cbcad4db2d47e2435b0bdc7ab529a6f26d27d84f53ef5f55229e6',[P],True)
o,y,B=a['o'],a['y'],a['B']
for g in (b,c):
 for name in ('o','y','B'):assert np.array_equal(a[name],g[name])
assert np.array_equal(a['I'],b['I'])
known=np.zeros(len(y),bool);known[a['I']]=True
X=np.stack([a['stash']['long']['count']!=B,b['stash']['long']['runs']!=B,c['stash']['long']!=B])
n=X.sum(0);out={}
margin=np.abs(a['p']-a['s'])
train=(o>=1483228800)&(a['t']<1577836800)
q=np.quantile(margin[train],[.2,.4,.6,.8]);bins=np.searchsorted(q,margin,side='right')
for yr,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 use=(o>=lo)&(o<hi)
 e=use&(y!=B); w=np.where(y,50/sum(use&y),50/sum(use&~y))
 base=float(w[use&~e].sum())
 mask=(n>0)&use
 parts=[np.flatnonzero(use&(a['M']==mm)&(B==p)&(known==kn)) for mm in np.unique(a['M'][use]) for p in (False,True) for kn in (False,True)]
 parts=[ix[bins[ix]==j] for ix in parts for j in range(5)]
 sim=[];rng=np.random.default_rng(16)
 for _ in range(4096):
  r=np.zeros(len(y),bool)
  for ix in parts:r[ix]=rng.permutation(mask[ix])
  sim.append(float(w[r&e].sum()))
 out[yr]=dict(n=int(sum(use)),base=base,flips=int(sum(mask)),common_errors=int(sum(e&~mask)),repairs=int(sum(e&mask)),oracle=base+float(w[e&mask].sum()),placebo_delta=np.quantile(sim,[.05,.5,.95]).tolist(),exclusive=[int(sum(e&x&(n==1))) for x in X],per_arm_flips=[int(sum(use&x)) for x in X],margin_bins=[dict(n=int(sum(use&(bins==j))),errors=int(sum(e&(bins==j))),flips=int(sum(mask&(bins==j))),repairs=int(sum(e&mask&(bins==j))),weighted_gain=float(w[e&mask&(bins==j)].sum())) for j in range(5)])
print(json.dumps(dict(cutoffs=q.tolist(),years=out)))
