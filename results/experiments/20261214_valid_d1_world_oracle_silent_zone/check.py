import hashlib,sys,json
from pathlib import Path
import numpy as np
def replay(f,pin,args):
 data=Path(f).read_bytes();assert hashlib.sha256(data).hexdigest()==pin
 sys.argv=[f,*args]
 env={'print':lambda *_:None}
 exec(compile(data,f,'exec'),env)
 return env
p,w,t,ke,bs,kb,bt,be,te,gd,ex=sys.argv[1:]
P=replay(p,'e5cdc2483b80350e8bee0a5b075ae49401f9da55e43364356377484dfe3cd9b7',[ke,bs,t,kb])
W=replay(w,'508e953e1cbce6bf9879e47ab1844ec0e06b18ec51f34ebd06226e08630b1291',[t,bt,be,te,gd,ex])
o,y,b=P['O'],P['y'],P['b']
assert np.array_equal(o,W['O']) and np.array_equal(y,W['y']) and np.array_equal(b,W['cut'])
m=(o>=1609459200)&np.isin(np.arange(len(o)),np.intersect1d(P['I'],W['I']))
e=m&(y!=b)
weights=np.where(y,.5/sum(m&y),.5/sum(m&~y))*100
p_union=np.any([P['zk'][x]!=b for x in [('long','BIT'),('long','KRA'),('near','BIT')]],axis=0)&m
s=m&(W['pred']['joint']!=b)
remaining=e&~p_union
def diagnostic(group, draws):
 rng=np.random.default_rng(16)
 g=[np.flatnonzero(m&(P['month']==k)&(b==label)&w) for k in np.unique(P['month'][m]) for label in (0,1) for w in group]
 sims=[]
 for _ in range(draws):
  q=np.zeros(len(y),bool)
  for ix in g:q[ix]=rng.permutation(s[ix])
  sims.append(float(weights[q&remaining].sum()))
 v=float(weights[s&remaining].sum())
 return dict(q=np.quantile(sims,[.05,.5,.95]).tolist(),upper=(1+sum(x>=v-1e-12 for x in sims))/(draws+1))
print(json.dumps(dict(n=int(sum(m)),zone=int(sum(m&~p_union)),remaining=int(sum(remaining)),zone_flips=int(sum(s&~p_union)),zone_repairs=int(sum(s&remaining)),zone_harms=int(sum(s&~e&~p_union)),gain=float(weights[s&remaining].sum()),placebo512=diagnostic([m],512),global4096=diagnostic([m],4096),stratified4096=diagnostic([p_union,~p_union],4096))))
