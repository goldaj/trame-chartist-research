import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:]));assert len(files)==4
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

from scipy.stats import rankdata
u=A.any(0);mask=A[0].astype(int)+2*A[1].astype(int)+4*A[2].astype(int)
T0=1577836800
base_rate=(sum(u&(t<T0)&e)+1)/(sum(u&(t<T0))+2)
prior=.5*base_rate+.25
N=len(t)
arms={}
for tag,kind in [('global64','global'),('typed64','typed'),('typed180','typedday'),('static','static')]:
 scores=np.full(N,prior);available=np.zeros(N,bool)
 for i in np.flatnonzero(u&(t>=T0)):
  hist=u&(t<orig[i])
  if kind=='static':hist&=t<T0
  if kind in ('typed','typedday','static'):hist&=(mask==mask[i])&(b==b[i])
  if kind=='typedday':hist&=t>=orig[i]-180*86400
  q=np.flatnonzero(hist)
  if kind in ('global','typed'):q=q[-64:]
  if len(q)<12:continue
  assert max(t[q])<orig[i]
  available[i]=True
  scores[i]=(e[q].sum()+16*prior)/(len(q)+16)
 arms[tag]=(available&(scores>.55),scores,available)
out={'train_disagrees':int(sum(u&(t<T0))),'prior':float(prior),'arms':{}}
for yr in (2020,2021):
 w=Y==np.datetime64(str(yr),'Y');ready=w&u
 wt=np.where(y,50/sum(w&y),50/sum(w&~y))*w;b0=float(wt[~e].sum());g=np.where(e,wt,-wt)
 out['arms'][yr]={'n':int(sum(w)),'eligible':int(sum(ready)),'base':b0,'oracle':b0+float(g[ready&e].sum()),'strategies':{}}
 for name,(flip,score,avail) in arms.items():
  stats=[];groups=[]
  for mo in np.unique(M[w]):
   q=w&(M==mo);stats.append([sum(q&flip&e&(y==v))-sum(q&flip&~e&(y==v)) for v in (0,1)]+[sum(q&(y==v)) for v in (0,1)])
   for d in (0,1):
    ix=np.flatnonzero(ready&q&(b==d));nn=int(sum(flip[ix]))
    if nn:groups.append((ix,nn))
  C=np.asarray(stats);rg=np.random.default_rng(42);R=C[rg.integers(len(C),size=(4096,len(C)))].sum(1);R=R[np.all(R[:,2:]>0,axis=1)]
  rg=np.random.default_rng(17);null=np.full(4096,b0)
  for ix,nn in groups:null+=np.array([g[rg.choice(ix,nn,replace=False)].sum() for _ in range(len(null))])
  ba=b0+float(g[flip].sum())
  out['arms'][yr]['strategies'][name]={'ba':ba,'n_estimate':int(sum(avail&w)),'repair':int(sum(w&flip&e)),'harm':int(sum(w&flip&~e)),
   'q05_pp':float(np.quantile(50*np.sum(R[:,:2]/R[:,2:],axis=1),.05)),'null_ge':float(np.mean(null>=ba-1e-10))}
print(json.dumps(out))
