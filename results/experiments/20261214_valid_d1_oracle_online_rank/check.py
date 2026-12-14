import hashlib,sys,json
from pathlib import Path
import numpy as np
def replay(f,pin,args):
 data=Path(f).read_bytes();assert hashlib.sha256(data).hexdigest()==pin
 sys.argv=[f,*args]
 env={'print':lambda *_:None}
 exec(compile(data,f,'exec'),env)
 return env
p,w,t,ke,bs,kb,bt,be,te,gd,ex,tree,dis=sys.argv[1:]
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
experts=np.stack([m&(P['zk'][x]!=b) for x in [('long','BIT'),('long','KRA'),('near','BIT')]]+list(families[1:]))
when=o+86400
choice=lambda delta: np.full(len(o),-1)
def route(delay):
 chosen=choice(delay)
 for i in np.flatnonzero(m):
  hi=o[i]-delay*86400
  j=m&(when<hi)&(when>=hi-30*86400)
  gain=experts[:,j].astype(int) @ np.where(e[j],1,-1)
  reward=gain/(experts[:,j].sum(1)+10)
  reward[~experts[:,i]]=-np.inf
  a=reward.argmax()
  if reward[a]>0: chosen[i]=a
 return chosen
months=P['month']
def aggregate(c):
 q=c>=0
 z=np.array([[sum(j&q&e&(y==k))-sum(j&q&~e&(y==k)) for k in (0,1)]+[sum(j&(y==k)) for k in (0,1)] for u in np.unique(months[m]) for j in [m&(months==u)]])
 r=z[np.random.default_rng(41).integers(0,len(z),(4096,len(z)))].sum(1)
 r=r[(r[:,2:]>0).all(1)]
 return dict(row=row(q),choices=[int(sum(c==k)) for k in range(6)],q05=float(np.quantile(50*(r[:,:2]/r[:,2:]).sum(1),.05)))
print(json.dumps(dict(base=base,current=aggregate(route(0)),stale=aggregate(route(30)))))
