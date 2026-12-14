import hashlib,sys,json
from pathlib import Path
import numpy as np
def replay(f,pin,args):
 data=Path(f).read_bytes();assert hashlib.sha256(data).hexdigest()==pin
 sys.argv=[f,*args]
 env={'print':lambda *_:None}
 exec(compile(data,f,'exec'),env)
 return env
p,w,t,ke,bs,kb,bt,be,te,gd,ex,tree,dis,fifo=sys.argv[1:]
P=replay(p,'e5cdc2483b80350e8bee0a5b075ae49401f9da55e43364356377484dfe3cd9b7',[ke,bs,t,kb])
W=replay(w,'508e953e1cbce6bf9879e47ab1844ec0e06b18ec51f34ebd06226e08630b1291',[t,bt,be,te,gd,ex])
o,y,b=P['O'],P['y'],P['b']
assert np.array_equal(o,W['O']) and np.array_equal(y,W['y']) and np.array_equal(b,W['cut'])
m=(o>=1609459200)&np.isin(np.arange(len(o)),np.intersect1d(P['I'],W['I']))
e=m&(y!=b)
weights=np.where(y,.5/sum(m&y),.5/sum(m&~y))*100
p_union=np.any([P['zk'][x]!=b for x in [('long','BIT'),('long','KRA'),('near','BIT')]],axis=0)&m
s=m&(W['pred']['joint']!=b)
src=Path(tree).read_bytes()
assert hashlib.sha256(src).hexdigest()=='84505e552843af5fb0db2d110ae73c2aa65ad7d7138a223ce39996be415765bf'
src=src.decode();needle=" out[name]={'train':int(sum(tr))}"
assert src.count(needle)==1
src=src.replace(needle," stash[name]=q.copy()\n"+needle)
sys.argv=[tree,kb,t];T={'stash':{},'print':lambda *_:None}
exec(compile(src,tree,'exec'),T)
assert np.array_equal(o,T['o']) and np.array_equal(y,T['y']) and np.array_equal(b,T['B'])
assert np.isin(np.flatnonzero(m),T['I']).all()
old=p_union|s
a=m&(T['stash']['long']['position']!=b)
old=p_union|s|a
src2=Path(dis).read_bytes()
assert hashlib.sha256(src2).hexdigest()=="356da79d23cdb5c2c1e4c9d1fe2d86f5e7af3912c01d375c22f9dd209abc67db"
assert src2.decode().count(needle)==1
sys.argv=[dis,kb,t];D={'stash':{},'print':lambda *_:None}
exec(compile(src2.decode().replace(needle," stash[name]=q.copy()\n"+needle),dis,'exec'),D)
assert np.array_equal(o,D['o']) and np.array_equal(y,D['y']) and np.array_equal(b,D['B'])
assert np.isin(np.flatnonzero(m),D['I']).all()
a=m&(D['stash']['long']['dislocation']!=b)
families=np.stack([p_union,s,old&~(p_union|s),a])
# Use the actual channel arm, also on dates where another family activates.
families[2]=m&(T['stash']['long']['position']!=b)
n=families.sum(0)
votes=(np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]).sum(0)+families[1:].sum(0))
score=lambda z:float(weights[z].sum())
base=score(m&~e)
def row(q):
 return [int(sum(q)),int(sum(q&e)),int(sum(q&~e)),base+score(q&e)-score(q&~e)]
assert sum(m)==354

src3=Path(fifo).read_bytes();assert hashlib.sha256(src3).hexdigest()=="bc27086b350cfa9ed64508addd8d67cb27f170d5ba3afa48fd2f3a1b18fc0035"
assert src3.decode().count(needle)==1
sys.argv=[fifo,kb,ke,t];Q={'stash':{},'print':lambda *_:None}
exec(compile(src3.decode().replace(needle," stash[name]=q.copy()\n"+needle),fifo,'exec'),Q)
assert np.array_equal(o,Q['o']) and np.array_equal(y,Q['y']) and np.array_equal(b,Q['B'])
assert np.isin(np.flatnonzero(m),Q['I']).all()
q=Q['stash']['long']['fifo']
f=m&(q!=b); assert len(np.unique(q[m]))==2
for v in [b]+[P['zk'][x] for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+[W['pred']['joint'],T['stash']['long']['position'],D['stash']['long']['dislocation']]:
 assert np.any(q[m]!=v[m]) and np.any(q[m]==v[m])

from itertools import combinations
arms=np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+list(families[1:])+[f])
labels=['parity_bit_long','parity_kra_long','parity_bit_near','world','channel','dislocation','fifo']
allm=arms.any(0)
assert len(labels)==len(arms)==7
july=int(np.datetime64('2021-07-01').astype('datetime64[s]').astype(int))
splits=(m&(o<july),m&(o>=july))
def oracle(q,subset):
 w=np.where(y,50/sum(subset&y),50/sum(subset&~y))
 return float(w[subset&(~e|q)].sum())

when=o+86400
tr=m&(when<july)
te=m&(o>=july)
assert not np.any(tr&te)
rot=list(combinations(range(7),4))
best=max(rot,key=lambda ids:oracle(arms[list(ids)].any(0),tr))
def route(ids):
 X=arms[list(ids)];switch=np.zeros(len(y),bool)
 for i in np.flatnonzero(te):
  q=m&(when<o[i])&(when>=o[i]-30*86400)
  ratio=(X[:,q].astype(int) @ np.where(e[q],1,-1))/(X[:,q].sum(1)+10)
  ratio[~X[:,i]]=-np.inf
  switch[i]=ratio.max()>0
 return switch
a=route(best);z=route(tuple(range(7)))
ww=np.where(y,50/sum(te&y),50/sum(te&~y));ds=np.where(e,ww,-ww)
b0=float(ww[te&~e].sum())
def r(q):return [b0+float(ds[q].sum()),int(sum(q&e)),int(sum(q&~e))]
D=arms[list(best)].any(0);assert np.all(~a|D)
groups=[]
for mo in np.unique(P['month'][te]):
 for k in (0,1):
  ix=np.flatnonzero(te&(P['month']==mo)&(b==k)&D);n=int(sum(a[ix]))
  if n:groups.append((ix,n))
assert sum(n for _,n in groups)==sum(a)
rng=np.random.default_rng(124);null=np.asarray([b0+sum(ds[rng.choice(ix,n,replace=False)].sum() for ix,n in groups) for _ in range(4096)])
print(json.dumps(dict(choice=[labels[k] for k in best],n=int(sum(te)),train=int(sum(tr)),base=b0,reduced=r(a),full=r(z),both=int(sum(a&z)),only_reduced=int(sum(a&~z)),only_full=int(sum(z&~a)),placebo=np.quantile(null,[.05,.5,.95]).tolist(),upper_tail=float(np.mean(null>=r(a)[0]-1e-10)))))
