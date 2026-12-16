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
peak=last.reshape(-1,4,6).sum(2).argmax(1)
z=(origin//H).astype(np.uint64);z=(z^(z>>16))*np.uint64(0x7feb352d);z=(z^(z>>15))*np.uint64(0x846ca68b)
rot=(z^(z>>16)).astype(np.int64)%4
states={"ratio":X,"concentration":3*X+HHbin,"phase":4*(3*X+HHbin)+peak,"rotation":4*(3*X+HHbin)+(peak+rot)%4}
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
side=p>thr
margin=np.abs(p-thr)
C=np.zeros(len(t),int)
for x in (False,True):
 bq=np.quantile(margin[fit&(side==x)],[.25,.5,.75])
 C[side==x]=4*int(x)+np.digitize(margin[side==x],bq)
def paircount(V,B):
 a=np.sort(V[~B]); k=V[B]
 low=np.searchsorted(a,k,side="left");hi=np.searchsorted(a,k,side="right")
 return float((low+hi).sum()/2),len(a)*len(k)
for mi,(lo,hi) in enumerate(((start,cut),(cut,end))):
 ix=np.flatnonzero(ready&(origin>=lo)&(t<hi)); e=(side[ix]!=y[ix]); g=C[ix]
 Scores={"weak_margin":-margin[ix],"past_only_ratio_frozen":walk(ix,states["ratio"],Y,False)[:,-1],"past_only_concentration_frozen":walk(ix,states["concentration"],Y,False)[:,-1],"past_only_ratio_online":walk(ix,states["ratio"],Y,True)[:,-1],"past_only_concentration_online":walk(ix,states["concentration"],Y,True)[:,-1],"oracle_realized_large":(Y[ix]==3).astype(float)}
 # Check a mutated future cannot change the paired online predictions up to the first changed target.
 changed=Y.copy();mid=len(ix)//2;changed[ix[mid:]]=(changed[ix[mid:]]+1)%4
 for key in ("ratio","concentration"): np.testing.assert_equal(walk(ix,states[key],changed,True)[:mid+1,-1],Scores["past_only_"+key+"_online"][:mid+1])
 stats={}
 for k,s in Scores.items():
  n,d=paircount(s,e)
  by=np.array([paircount(s[g==j],e[g==j]) for j in np.unique(g)])
  stats[k]=dict(auc=n/d,matched_auc=by[:,0].sum()/by[:,1].sum())
 results[str(mi+1)]=dict(n=len(ix),errors=int(e.sum()),arms=stats)
print(json.dumps(dict(train=int(fit.sum()),results=results),indent=2))
