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
g=[np.flatnonzero(m&(P['month']==k)&(b==label)) for k in np.unique(P['month'][m]) for label in (0,1)]
rng=np.random.default_rng(16);sim=[]
for _ in range(512):
 q=np.zeros(len(y),bool)
 for ix in g:q[ix]=rng.permutation(s[ix])
 sim.append(float(weights[q&remaining].sum()))
score=lambda a:float(weights[a].sum())
print(json.dumps(dict(n=int(sum(m)),base=score(m&~e),old_repairs=int(sum(e&p_union)),new_only=int(sum(remaining&s)),arms_agree_repair=int(sum(s&e&p_union)),harms=int(sum(s&~e)),new_changes=int(sum(s)),old_oracle=score(m&(~e|p_union)),joint_oracle=score(m&(~e|p_union|s)),marginal=score(remaining&s),placebo=list(np.quantile(sim,[.05,.5,.95])))))
