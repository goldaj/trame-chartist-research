import sys,json,hashlib
from pathlib import Path
import numpy as np
adapter=Path(sys.argv[3])
assert hashlib.sha256(adapter.read_bytes()).hexdigest()=="d49f68da4ae0151121901000f64880686815fd602b0bd7867d8d2e2d65a8cac2"
G={}
exec(compile(adapter.read_text().split('print(json.dumps(out))')[0],str(adapter),'exec'),G)
Y,T,M,chain,btc,q,matched=[G[k] for k in ('Y','T','M','chain','btc','gated_twin','matched')]
assert len(Y)==364
d=q!=T;err=T!=Y
parts=np.bincount(Y.astype(int),minlength=2)
wt=.5/parts[Y.astype(int)]
c=np.where(err,wt,-wt)
target=float(c[d].sum())
bal=G['ba']
rng=np.random.default_rng(42)
out=dict(n=len(Y),paired=int(sum(matched)),repairs=int(sum(d&err)),harms=int(sum(d&~err)),score=bal(q,Y),TWIN=bal(T,Y),diff_vs_chain=bal(q,Y)-bal(chain,Y),coverage={},p_loo={},true_class={})
for a in (False,True):
 k=Y==a
 out['true_class'][str(a)]=dict(repairs=int(sum(d&err&k)),harms=int(sum(d&~err&k)),weighted_gain=float(c[d&k].sum()))
for label,pool in [('chain',chain!=T),('chain_btc',(chain!=T)|(btc!=T))]:
 groups=[]
 assert np.all(~d|pool)
 for mo in np.unique(M):
  for h in (False,True):
   for a in (False,True):
     m=(M==mo)&(T==h)&(matched==a);i=np.flatnonzero(m&pool);n=int(sum(m&d))
     assert len(i)>=n
     if n:groups.append((i,n))
 null=[sum(c[rng.choice(i,n,replace=False)].sum() for i,n in groups) for j in range(4096)]
 out['coverage'][label]={'possible':int(sum(pool)),'swaps':int(sum(d)),'quantiles':np.quantile(null,[.05,.5,.95]).tolist(),'ge_observed':float(np.mean(np.asarray(null)>=target-1e-12))}
for mo in np.unique(M):
 k=M!=mo
 out['p_loo'][str(mo)]=[bal(q[k],Y[k])-bal(T[k],Y[k]),bal(q[k],Y[k])-bal(chain[k],Y[k])]
print(json.dumps(out))
