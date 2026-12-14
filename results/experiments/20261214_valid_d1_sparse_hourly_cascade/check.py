import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:-1]));assert len(files)==4
hs=['2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','204059377f0098d2b4985c343d3b355bdb49cef80da10abdd686c03f2cbbcbdb','930154dc45fc5e766e052c52cb07b47296d4b702d159d5968f427867d5ef8ccd','b8f61f41e02140fbbf84c83196fa23f2ed7a30ae898dd88f22dbaaa7d7d368ac']
for f,h in zip(files,hs):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
maps=list(map(np.load,files))
t=maps[0]['t'];assert len(t)==1826 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=maps[0]['y'].astype(bool);p=maps[0]['prior'];b=maps[0]['additive']>p
W=[]
for a,k,bk,n in zip(maps[1:],('oilsync','cross','cross'),('additive','base','base'),(75,285,9)):
 assert np.array_equal(a['t'],t) and np.array_equal(a['prior'],p) and np.array_equal(a['y'],y) and np.array_equal(a[bk]>p,b)
 v=(a[k]>p)!=b;assert v.sum()==n,(k,v.sum(),n);W.append(v)
A=np.stack(W); assert np.unique(A,axis=0).shape[0]==3
e=b!=y
orig=t-86400; M=orig.astype('datetime64[s]').astype('datetime64[M]'); Y=t.astype('datetime64[s]').astype('datetime64[Y]')

from scipy.special import expit
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score
H=3600;D=24*H
c=Path(sys.argv[-1]);assert hashlib.sha256(c.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
hz=np.load(c); hh=hz['t']-H
assert max(hz['t'])<1640995200 and np.all(hh%H==0) and np.all(np.diff(hh)>0)
bank=dict(zip(hh,hz['cut']-hz['prior']))
u=A.any(0)
def cascade(delay):
 z=np.full((len(t),3),np.nan)
 for j in np.flatnonzero(u):
  stop=orig[j]-delay*D-H
  k=np.arange(stop-24*H,stop,H)
  assert len(k)==24 and max(k)+2*H<=orig[j]
  if all(v in bank for v in k):
   f=np.asarray([bank[v] for v in k]);a=(f>0)==b[j]
   z[j]=[a.mean(),(1 if b[j] else -1)*f.mean(),a[12:].mean()-a[:12].mean()]
 return z
F=np.c_[b,abs(maps[0]['additive']-p),A.sum(0),cascade(0),cascade(7)]
ready=u&np.isfinite(F).all(1); tr=ready&(t<1577836800)
out={'train':int(sum(tr))};decisions={}
for name,cols in [('joint',[0,1,2]),('alignment',[0,1,2,3]),('cascade',list(range(6))),('lag',[0,1,2,6,7,8])]:
 f0=F[:,cols];sd=f0[tr].std(0);sd[sd==0]=1
 z=(f0-f0[tr].mean(0))/sd
 X=np.c_[np.ones(len(t)),z];V=X[tr];Z=e[tr]
 def loss(x):
  l=V@x
  return float(np.mean(np.logaddexp(0,l)-Z*l)+.05*x[1:]@x[1:]),V.T@(expit(l)-Z)/len(Z)+.1*np.r_[0,x[1:]]
 fit=minimize(loss,np.zeros(V.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-7
 pred=expit(X@fit.x);flip=ready&(pred>.5)
 row={}
 for yr in (2020,2021):
  w=Y==np.datetime64(str(yr),'Y');us=w&ready
  wt=np.where(y,50/sum(y&w),50/sum(~y&w))*w
  b0=float(wt[~e].sum());g=np.where(e,wt,-wt);ba=b0+float(g[flip].sum())
  groups=[]; stats=[]
  for mo in np.unique(M[w]):
   q=w&(M==mo); stats.append([sum(q&flip&e&(y==v))-sum(q&flip&~e&(y==v)) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
   for v in (0,1):
    ix=np.flatnonzero(us&q&(b==v));k=int(sum(flip[ix]))
    if k:groups.append((ix,k))
  rg=np.random.default_rng(17)
  null=np.array([b0+sum(g[rg.choice(ix,k,replace=False)].sum() for ix,k in groups) for _ in range(4096)])
  stats=np.asarray(stats);rgs=np.random.default_rng(42); R=stats[rgs.integers(len(stats),size=(4096,len(stats)))].sum(1)
  R=R[np.all(R[:,2:]>0,axis=1)]
  row[yr]=dict(ba=ba,baseline=b0,n=int(sum(w)),ready=int(sum(us)),eligible=int(sum(w&u)),
    auc=float(roc_auc_score(e[us],pred[us])),r=int(sum(w&flip&e)),h=int(sum(w&flip&~e)),
    q05=float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05)),null95=float(np.quantile(null,.95)),null_ge=float(np.mean(null>=ba-1e-10)))
 out[name]=row;decisions[name]=flip
out['changes_vs_joint']={k:{yr:int(sum((v!=decisions['joint'])&(Y==np.datetime64(str(yr),'Y')))) for yr in (2020,2021)} for k,v in decisions.items()}
print(json.dumps(out))
