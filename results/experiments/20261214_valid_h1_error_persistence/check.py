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

from scipy.special import expit
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score
X=np.vstack((X,A)); active=known&X.any(0)
width=np.zeros(len(y));pos=np.zeros(len(y))
width[tree['I']]=np.log(np.maximum(tree['width'],1e-10));pos[tree['I']]=tree['pos']
marg=np.abs(a['p']-a['s'])
V=np.column_stack([B,marg,width,pos,*list(X),marg*width])

e=y!=B;t=a['t']
assert np.all(t-o==3600) and np.all(np.diff(o)>0)
def history(delay):
 stop=np.searchsorted(t,o-(1+delay)*3600,side='right')
 start=np.searchsorted(o,o-(49+delay)*3600,side='left')
 def ct(v):
  p=np.r_[0,np.cumsum(v)]
  return p[stop]-p[start]
 k=np.arange(len(t));assert np.all(stop<=k) and np.all(stop>=start)
 n=stop-start
 nc=np.where(B,ct(B),ct(~B))
 m=np.where(B,ct(B&e),ct(~B&e))
 return n,(ct(e)+.5)/(n+1),(m+.5)/(nc+1)
n,h,c=history(0);n7,h7,c7=history(168)
active&=(n==48)&(n7==48)
V=np.column_stack([V,h,c,h7,c7])
train=(o>=1577836800)&(t<1609459200)
test=o>=1609459200
tr=train&active;te=test&active
ww=np.where(y,.5/sum(train&y),.5/sum(train&~y)); ws=ww[tr]/ww[tr].sum()
wt=np.where(y,50/sum(test&y),50/sum(test&~y));D=np.where(e,wt,-wt)
base=float(wt[test&~e].sum())
out={}
for name,cols in [('joint',list(range(9))),('recent',list(range(10))),('conditional',list(range(11))),('week_shift',list(range(9))+[11,12])]:
 W=V[:,cols]; Z=(W-W[tr].mean(0))/W[tr].std(0)
 Z=np.column_stack((np.ones(len(y)),Z))
 U=Z[tr];Y=e[tr]
 def loss(x):
  l=U@x
  return float(np.dot(ws,np.logaddexp(0,l)-Y*l)+.05*x[1:]@x[1:]),U.T@(ws*(expit(l)-Y))+.1*np.r_[0,x[1:]]
 f=minimize(loss,np.zeros(U.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert f.success or np.linalg.norm(f.jac)<1e-7
 pred=expit(Z@f.x);sw=te&(pred>.5)
 G=[]
 for mo in np.unique(a['M'][te]):
  for b in (0,1):
   ix=np.flatnonzero(te&(a['M']==mo)&(B==b));n=int(sum(sw[ix]))
   if n:G.append((ix,n))
 rng=np.random.default_rng(42)
 null=np.asarray([base+sum(D[rng.choice(ix,n,replace=False)].sum() for ix,n in G) for _ in range(2048)])
 out[name]=dict(ba=base+float(D[sw].sum()),auc=float(roc_auc_score(e[te],pred[te])),r=int(sum(sw&e)),h=int(sum(sw&~e)),pctl=np.quantile(null,[.05,.5,.95]).tolist())
print(json.dumps(dict(train=int(sum(tr)),valid=int(sum(te)),base=base,out=out)))
