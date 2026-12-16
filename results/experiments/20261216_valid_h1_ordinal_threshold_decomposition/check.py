from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
H=3600
ep=lambda s:int(np.datetime64(s,"s").astype("int64"))
start,cut,end=map(ep,("2018-01-01","2020-01-01","2022-01-01"))
c,a=B["read"]("H1",Path("input"),H); before=c<end;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
origin=t-h;assert h==H and np.all(t<end)
q=origin[:,None]-np.arange(49,0,-1)[None,:]*H
ix,present=B["exact"](c,q)
assert np.all(q<origin[:,None])
d=np.abs(np.diff(np.log(np.maximum(a[ix,3],1e-100)),axis=1))
last=d[:,24:];med=np.median(last,axis=1);old=np.median(d[:,:24],axis=1)
ready=ok&valid&present.all(1)&(med>0)&(old>0)
fit=ready&(t<start)
sc=amp/np.maximum(med,1e-100)
E=np.quantile(sc[fit],[.25,.5,.75])
Y=np.digitize(sc,E)
X=np.digitize(med/np.maximum(old,1e-100),[.8,1.25])
HH=(last**2).sum(1)/np.maximum(last.sum(1)**2,1e-100)
HHbin=np.digitize(HH,np.quantile(HH[fit],[1/3,2/3]))

Z=np.column_stack((np.log(np.maximum(med,1e-100)/np.maximum(old,1e-100)),np.log(np.maximum(HH,1e-100))))
base=(Z[fit].mean(0),Z[fit].std(0))
z=np.clip((Z-base[0])/np.maximum(base[1],1e-100),-4,4)
v,k=z.T;one=np.ones(len(v))
A={"ratio_linear":np.c_[one,v],"shape_linear":np.c_[one,v,k],"shape_quadratic":np.c_[one,v,k,v*v,k*k,v*k]}
states={"concentration":3*X+HHbin}
sig=lambda x:1/(1+np.exp(-np.clip(x,-40,40)))
def logwalk(ix,M,Y,on):
 C=np.zeros((M.shape[1],3))
 u=Y[:,None]<=np.arange(3)[None,:]
 F=M[fit]
 for _ in range(300):
  P=sig(F@C)
  g=F.T@(P-u[fit])/len(F)
  g[1:]+=.01*C[1:]
  C-=.1*g
 res=np.empty((len(ix),4));prev=-1
 for m,j in enumerate(ix):
  assert prev<=origin[j]
  x=M[j];p=sig(x@C)
  res[m]=np.diff(np.r_[0,np.sort(p),1])
  if on:
   g=x[:,None]*(p-u[j])[None,:]
   g[1:]+=.01*C[1:]
   C-=.03/(1+m/256)**.5*g
  prev=t[j]
 return res
def walk(ix,state,Y,online):
 h=np.ones((36,4))
 np.add.at(h,(state[fit],Y[fit]),1)
 P=np.empty((len(ix),4));prev=-1
 for m,j in enumerate(ix):
  assert prev<=origin[j]
  row=h[state[j]];P[m]=row/row.sum()
  if online: h[state[j],Y[j]]+=1
  prev=t[j]
 return P

results={}
for mi,(lo,hi) in enumerate(((start,cut),(cut,end))):
 ix=np.flatnonzero(ready&(origin>=lo)&(t<hi)); assert len(ix)==17519
 target=Y[ix];real=target[:,None]<=np.arange(3)[None,:]
 cp=walk(ix,states["concentration"],Y,True)
 lp=logwalk(ix,A["shape_linear"],Y,True)
 cb=(cp.cumsum(1)[:,:3]-real)**2
 lb=(lp.cumsum(1)[:,:3]-real)**2
 np.testing.assert_allclose([cb.mean(),lb.mean()],[(.20572863625598758,.20569042440238963),(.2040993328841471,.20361501529577564)][mi],atol=1e-12,rtol=0)
 def logloss(P):
  q=np.maximum(P,1e-6);q=q/q.sum(1,keepdims=True)
  return -np.log(q[np.arange(len(ix)),target])
 g=np.unique((origin[ix]-lo)//(7*24*H),return_inverse=True)[1]
 rng=np.random.default_rng(20261216+mi)
 samples=rng.integers(g.max()+1,size=(4000,g.max()+1))
 N=np.bincount(g)[samples].sum(1)
 def compare(b,l):
  delta=l-b
  bs=np.bincount(g,weights=delta)[samples].sum(1)/N
  return dict(reference=float(b.mean()),linear=float(l.mean()),delta_ci=np.quantile(bs,[.025,.975]).tolist(),weeks_linear_better=int((np.bincount(g,weights=delta)<0).sum()))
 results[str(mi+1)]=dict(n=len(ix),blocks=int(g.max()+1),ordinal_total=compare(cb.mean(1),lb.mean(1)),thresholds=[compare(cb[:,j],lb[:,j]) for j in range(3)],log_loss=compare(logloss(cp),logloss(lp)),linear_prob_below_floor=int((lp<1e-6).sum()))
print(json.dumps(results,indent=2,allow_nan=False))
