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
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
origin=t-h;assert h==24*H and np.all(t<end) and (origin%h==0).all()
q=origin[:,None]-np.arange(49,0,-1)[None,:]*H
ix,present=B["exact"](c,q)
assert np.all(q<origin[:,None])
d=np.abs(np.diff(np.log(np.maximum(a[ix,3],1e-100)),axis=1))
last=d[:,24:];med=np.median(last,axis=1);old=np.median(d[:,:24],axis=1)
ready=ok&valid&present.all(1)&(med>0)&(old>0)

qx=origin[:,None]-np.arange(49,24,-1)[None,:]*H
jx,has=B["exact"](c,qx)
lag=np.abs(np.diff(np.log(np.maximum(a[jx,3],1e-100)),axis=1))
ready &= has.all(1)
fit=ready&(t<start)

sc=amp/np.maximum(med,1e-100)
E=np.quantile(sc[fit],[.25,.5,.75])
Y=np.digitize(sc,E)
X=np.digitize(med/np.maximum(old,1e-100),[.8,1.25])
HH=(last**2).sum(1)/np.maximum(last.sum(1)**2,1e-100)
HHbin=np.digitize(HH,np.quantile(HH[fit],[1/3,2/3]))

LL=(lag**2).sum(1)/np.maximum(lag.sum(1)**2,1e-100)
Lbin=np.digitize(LL,np.quantile(LL[fit],[1/3,2/3]))
states={"ratio":X,"concentration":3*X+HHbin,"lag24":3*X+Lbin}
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
 ix=np.flatnonzero(ready&(origin>=lo)&(t<hi)); assert len(ix)>700
 target=Y[ix];real=target[:,None]<=np.arange(3)[None,:]
 grp=(origin[ix]-lo)//(14*24*H);g=np.unique(grp,return_inverse=True)[1]
 rng=np.random.default_rng(20261216+mi)
 samples=rng.integers(g.max()+1,size=(4000,g.max()+1))
 N=np.bincount(g)[samples].sum(1)
 report={}
 for on in (False,True):
  alt=Y.copy();j=len(ix)//2;alt[ix[j:]]=(alt[ix[j:]]+1)%4
  allpred={k:walk(ix,z,Y,on) for k,z in states.items()}
  for k,pred in allpred.items():
   np.testing.assert_equal(pred[:j+1],walk(ix,states[k],alt,on)[:j+1])
   b=((pred.cumsum(1)[:,:3]-real)**2).mean(1)
   w=((allpred["ratio"].cumsum(1)[:,:3]-real)**2).mean(1)
   err=np.bincount(g,weights=b-w)[samples].sum(1)/N
   wl=((allpred["lag24"].cumsum(1)[:,:3]-real)**2).mean(1)
   el=np.bincount(g,weights=b-wl)[samples].sum(1)/N
   mode=pred.argmax(1)
   report[k+("_online" if on else "_frozen")]=dict(exact=float((mode==target).mean()),ordinal_brier=float(b.mean()),delta_ci=np.quantile(err,[.025,.975]).tolist(),delta_vs_lag_ci=np.quantile(el,[.025,.975]).tolist(),changed_vs_ratio=int((mode!=allpred["ratio"].argmax(1)).sum()))
 actual=y[ix]; good=((p[ix]>thr[ix])==actual)
 results[str(mi+1)]=dict(test=len(ix),blocks=int(g.max()+1),twin_ba=50*(good[actual].mean()+good[~actual].mean()),report=report)
print(json.dumps(dict(train=int(fit.sum()),quartiles=E.tolist(),test=results),indent=2,allow_nan=False))
