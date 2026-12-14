import numpy as np,sys,json,hashlib
from pathlib import Path
from itertools import combinations
files=list(map(Path,sys.argv[1:]));assert len(files)==2
hs=['ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01']
for f,h in zip(files,hs):assert hashlib.sha256(f.read_bytes()).hexdigest()==h
maps=list(map(np.load,files))
t=maps[0]['t'];assert len(t)==43800 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=maps[0]['y'].astype(bool);p=maps[0]['prior'];b=maps[0]['cut']>p
W=[]
for a,k,bk,n in zip(maps[1:],('min5',),('cut',),(10482,)):
 assert np.array_equal(a['t'],t) and np.array_equal(a['prior'],p) and np.array_equal(a['y'],y) and np.array_equal(a[bk]>p,b)
 v=(a[k]>p)!=b;assert n is None or v.sum()==n,(k,v.sum(),n);W.append(v)
A=np.stack(W); assert np.unique(A,axis=0).shape[0]==1
e=b!=y
orig=t-3600; M=orig.astype('datetime64[s]').astype('datetime64[M]'); Y=t.astype('datetime64[s]').astype('datetime64[Y]')
A=np.array([(maps[1][k]>p)!=b for k in ('min1','min5','min15')])
assert sum(A[1])==10482 and np.unique(A,axis=0).shape[0]==3
code=np.array([1,2,4])@A
cut0=1577836800; train=t<cut0
pi=y[train].mean();assert .4<pi<.6
r=np.where(e,1.,-1.)*np.where(y,.5/pi,.5/(1-pi))
def cp(a):return np.r_[0,np.cumsum(a)]
bits=np.zeros((len(t),4),bool)
for d in (0,1):
 rr=(b==d)&(code>0)
 for k in range(1,8):
  g=(b==d)&(code==k); i=np.flatnonzero(g)
  gn,gr=cp(g),cp(g*r); bn,br=cp(rr),cp(rr*r)
  for j,(hrs,lag) in enumerate([(None,0),(720,0),(168,0),(168,168)]):
   end=orig[i]-lag*3600
   u=np.searchsorted(t,end,side='left')
   l=np.zeros_like(u) if hrs is None else np.searchsorted(t,end-hrs*3600,side='left')
   assert np.all(u<=i) and np.all(l<=u)
   denom=bn[u]-bn[l]; center=(br[u]-br[l])/np.maximum(1,denom)
   edge=(gr[u]-gr[l]+24*center)/(gn[u]-gn[l]+24)
   bits[i,j]=(edge>0)
last=[bits[:,j] for j in range(4)]
arms={'cut':np.zeros(len(t),bool),'majority':A.sum(0)>=2,
      'oracle_with_answers':(code!=0)&e}
arms.update(dict(zip(['cumulative','720h','168h','168h_lag7d'],last)))
out={}
for yr,start,end in [(2020,cut0,1609459200),(2021,1609459200,1640995200)]:
 w=(t>=start)&(t<end);out[yr]={'n':int(sum(w)),'eligible':int(sum(w&(code!=0))), 'arms':{}}
 for k,flip in arms.items():
  gain=np.where(e,1,-1)*flip
  pred=b^flip
  def v(m):return [int(sum(gain[m&(y==c)])) for c in (0,1)]+[int(sum(m&(y==c))) for c in (0,1)]
  monthly=np.array([v(w&(M==mo)) for mo in np.unique(M[w])]);g=np.random.default_rng(42)
  R=monthly[g.integers(0,len(monthly),size=(4096,len(monthly)))].sum(1); ok=np.all(R[:,2:]>0,axis=1)
  out[yr]['arms'][k]={'BA':float(50*sum(np.mean((pred==y)[w&(y==c)]) for c in (0,1))),
     'repairs':int(sum(w&flip&e)),'harms':int(sum(w&flip&~e)),
     'q05_pp':float(np.quantile(50*np.sum(R[ok,:2]/R[ok,2:],axis=1),.05))}
print(json.dumps(out))
