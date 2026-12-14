import sys,json,hashlib
from pathlib import Path
import numpy as np
W,R,H,T,K,P=sys.argv[1:]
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
tree=run(T,'4a8de839288a90921f01a1aed6dd2e08dbad133a3a967c76cab43346d8c6d8f1',[K,P],False)
for v in ('o','y','B'):assert np.array_equal(a[v],tree[v])
A=tree['stash']['long']['position']!=B

width=np.zeros(len(y));width[tree['I']]=tree['width']
cov=np.zeros(len(y),bool);cov[tree['I']]=True
bound=np.quantile(width[cov&(o>=1483228800)&(a['t']<1577836800)],[1/3,2/3])
bins=np.searchsorted(bound,width,side='right')
err=y!=B
train=cov&A&(o>=1577836800)&(a['t']<1609459200)
test=(o>=1609459200)
q=np.zeros(len(y),bool); cells=[]
for i in range(3):
 for b0 in (0,1):
  m=(bins==i)&(B==b0)&cov&A
  n=int(sum(train&m));k=int(sum(train&m&err));p=k/max(1,n);z=1.6448536269514722
  low=(p+z*z/2/n-z*np.sqrt((p*(1-p)+z*z/4/n)/n))/(1+z*z/n) if n else 0
  admit=n>=80 and low>.5
  if admit:q|=m&test
  cells.append([i,b0,n,k,float(low),bool(admit),int(sum(test&m)),int(sum(test&m&err))])
w=np.where(y,50/sum(test&y),50/sum(test&~y));b=float(w[test&~err].sum())
delta=np.where(err,w,-w)
g=[]
for k in np.unique(a['M'][test]):
 for v in (0,1):
  ix=np.flatnonzero(test&cov&A&(a['M']==k)&(B==v));n=int(sum(q[ix]))
  if n:g.append((ix,n))
rng=np.random.default_rng(42)
null=np.array([b+sum(delta[rng.choice(ix,n,replace=False)].sum() for ix,n in g) for _ in range(1024)])
print(json.dumps(dict(cells=cells,n=int(sum(test)),base=b,tree=b+float(delta[test&A].sum()),gate=b+float(delta[q].sum()),repairs=int(sum(q&err)),harms=int(sum(q&~err)),null=np.quantile(null,[.05,.5,.95]).tolist())))
