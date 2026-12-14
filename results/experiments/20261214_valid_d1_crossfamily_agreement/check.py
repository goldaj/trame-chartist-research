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
p2=(np.stack([P['zk'][x]!=b for x in [('long','BIT'),('long','KRA'),('near','BIT')]]).sum(0)>=2)&m
out={}
for name,v in [('world',s),('parity',p_union),('parity2',p2),('both',p_union&s)]:
 r=e&v; h=m&~e&v
 blocks=np.array([[sum(z&r&(y==c))-sum(z&h&(y==c)) for c in (0,1)]+[sum(z&(y==c)) for c in (0,1)] for k in np.unique(P['month'][m]) for z in [m&(P['month']==k)]])
 a=blocks[np.random.default_rng(42).integers(0,len(blocks),(4096,len(blocks)))].sum(1)
 out[name]=dict(n=int(v.sum()),repairs=int(r.sum()),harms=int(h.sum()),ba=float(weights[m&((y==b)^v)].sum()),q05_delta_pp=float(np.quantile(50*np.sum(a[:,:2]/a[:,2:],axis=1),.05)))
print(json.dumps(dict(n=int(sum(m)),base=float(weights[m&~e].sum()),arms=out)))
