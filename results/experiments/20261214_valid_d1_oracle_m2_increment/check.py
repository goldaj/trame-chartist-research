import hashlib,sys,json
from pathlib import Path
import numpy as np
def replay(f,pin,args):
 data=Path(f).read_bytes();assert hashlib.sha256(data).hexdigest()==pin
 sys.argv=[f,*args]
 env={'print':lambda *_:None}
 exec(compile(data,f,'exec'),env)
 return env
p,w,t,ke,bs,kb,bt,be,te,gd,ex,tree,dis,fifo,ads,csv_ads,m2,xlsx=sys.argv[1:]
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

Z=Path(ads).read_bytes();assert hashlib.sha256(Z).hexdigest()=="3246d04c45829ade7b195e53769e639ab3dc543f76219802e70704980c70086b"
needle=' q=pp>s;out[name]={}'
assert Z.decode().count(needle)==1
sys.argv=[ads,csv_ads,t]
G={'stash':{},'print':lambda *_:None}
exec(compile(Z.decode().replace(needle,' q=pp>s;out[name]={};stash[name]=q.copy()'),ads,'exec'),G)
assert np.array_equal(o,G['o']*86400) and np.array_equal(y,G['y']) and np.array_equal(b,G['B'])
assert G['ok'][m].all()
new=G['stash']['level']
assert len(np.unique(new[m]))==2
for v in [b,q,W['pred']['joint'],T['stash']['long']['position'],D['stash']['long']['dislocation']]+[P['zk'][x] for x in [('long','BIT'),('long','KRA'),('near','BIT')]]:
 assert np.any(new[m]!=v[m]) and np.any(new[m]==v[m])
sil7=m&(n==0)&~f
silent=sil7&(new==b)
assert int(sum(e&silent))==9
M=Path(m2).read_bytes()
assert hashlib.sha256(M).hexdigest()=='9cff4731a0b89a70f16b1ca6dac5f51bc8ce4d8a8da114cbda982b1413975d93'
assert M.decode().count(needle)==1
sys.argv=[m2,xlsx,t]
F={'stash':{},'print':lambda *_:None}
exec(compile(M.decode().replace(needle,' q=pp>s;out[name]={};stash[name]=q.copy()'),m2,'exec'),F)
assert np.array_equal(o,F['o']*86400) and np.array_equal(y,F['y']) and np.array_equal(b,F['B'])
assert F['ok'][m].all()
arm=F['stash']['acc']
assert len(np.unique(arm[m]))==2
for v in [b,q,new,W['pred']['joint'],T['stash']['long']['position'],D['stash']['long']['dislocation']]+[P['zk'][x] for x in [('long','BIT'),('long','KRA'),('near','BIT')]]:
 assert np.any(arm[m]!=v[m]) and np.any(arm[m]==v[m])
miss=e&silent
fresh=m&(arm!=b)
ixs=[np.flatnonzero(m&(P['month']==k)&(b==l)&(silent==c)) for k in np.unique(P['month'][m]) for l in (0,1) for c in (0,1)]
rng=np.random.default_rng(16);null=[]
for _ in range(4096):
 r=np.zeros(len(y),bool)
 for ix in ixs:r[ix]=rng.permutation(fresh[ix])
 null.append(score(r&miss))
prev=base+score(e&~silent)
print(json.dumps(dict(base=base,old_ceiling=prev,new_ceiling=prev+score(fresh&miss),remaining=int(sum(miss&~fresh)),new_repairs=int(sum(miss&fresh)),new_harms=int(sum(fresh&silent&~e)),only_silent=row(fresh&silent),overall=row(fresh),placebo=np.quantile(null,[.05,.5,.95]).tolist(),upper_tail=float(np.mean(np.asarray(null)>=score(fresh&miss)-1e-10)))))
