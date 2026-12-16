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
def decompose(P,Q,ncells):
 unc=float(Q.var()); raw=float(((P-Q)**2).mean());pred_band=np.empty_like(P)
 cal=0.;resolve=0.
 binid=np.minimum(np.floor(P*ncells).astype(int),ncells-1)
 for b in np.unique(binid):
  m=binid==b; z=P[m].mean();q=Q[m].mean();w=m.mean();pred_band[m]=z
  cal+=w*(z-q)**2;resolve+=w*(q-Q.mean())**2
 lump=float(((pred_band-Q)**2).mean())
 assert abs(lump-(unc+cal-resolve))<1e-12
 return dict(brute=raw,calibration=cal,resolution=resolve,uncertainty=unc,residual=raw-lump,bins=int(len(np.unique(binid))))
results={}
for mi,(lo,hi) in enumerate(((start,cut),(cut,end))):
 ix=np.flatnonzero(ready&(origin>=lo)&(t<hi)); assert len(ix)==17519
 labels=Y[ix,None]<=np.arange(3)[None,:]
 report={}
 for on in (False,True):
  for key in ("ratio","concentration"):
   P=walk(ix,states[key],Y,on).cumsum(1)[:,:3]
   alt=Y.copy();mid=len(ix)//2;alt[ix[mid:]]=(alt[ix[mid:]]+1)%4
   np.testing.assert_equal(P[:mid+1],walk(ix,states[key],alt,on).cumsum(1)[:mid+1,:3])
   for bins in (20,40):
    rows=[decompose(P[:,k],labels[:,k],bins) for k in range(3)]
    means={k:float(np.mean([x[k] for x in rows])) for k in rows[0] if k!="bins"}
    report[key+("_online" if on else "_frozen")+"_"+str(bins)]=dict(means=means,thresholds=rows)
 results[str(mi+1)]=dict(n=len(ix),arms=report)
print(json.dumps(dict(train=int(fit.sum()),results=results),indent=2))
