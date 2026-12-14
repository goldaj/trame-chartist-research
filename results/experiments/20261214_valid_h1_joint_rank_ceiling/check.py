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
train=(o>=1577836800)&(t<1609459200)
test=o>=1609459200
tr=train&active;te=test&active
ww=np.where(y,.5/sum(train&y),.5/sum(train&~y)); ws=ww[tr]/ww[tr].sum()
wt=np.where(y,50/sum(test&y),50/sum(test&~y));D=np.where(e,wt,-wt)
base=float(wt[test&~e].sum())
out={}
for name,cols in [('direction',[0]),('joint',list(range(9)))]:
 W=V[:,cols]; Z=(W-W[tr].mean(0))/W[tr].std(0)
 Z=np.column_stack((np.ones(len(y)),Z))
 U=Z[tr];Y=e[tr]
 def loss(x):
  l=U@x
  return float(np.dot(ws,np.logaddexp(0,l)-Y*l)+.05*x[1:]@x[1:]),U.T@(ws*(expit(l)-Y))+.1*np.r_[0,x[1:]]
 f=minimize(loss,np.zeros(U.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert f.success or np.linalg.norm(f.jac)<1e-7
 pred=expit(Z@f.x);sw=te&(pred>.5)

 order=np.flatnonzero(te);order=order[np.argsort(-pred[order],kind='stable')]
 vals=pred[order]
 borders=np.r_[0,np.flatnonzero(vals[:-1]!=vals[1:])+1,len(order)]
 drift=np.r_[0,np.cumsum(D[order])]
 s0=int(borders[np.argmax(drift[borders])])
 true=np.r_[0,np.cumsum(np.sort(wt[te&e])[::-1])]
 row=lambda k:[int(k),base+float(drift[k]),int(sum(e[order[:k]])),base+float(true[min(k,len(true)-1)])]
 out[name]=dict(best=row(s0),threshold_limited=len(borders),counts={str(k):row(max(borders[borders<=int(k*len(order)/100)])) for k in (1,2,5,10,20,50,100)})
print(json.dumps(dict(train=int(sum(tr)),valid=int(sum(te)),base=base,out=out)))
