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
hh_edges=np.quantile(HH[fit],[1/3,2/3])
states={"ratio":X,"recent":3*X+np.digitize(HH,hh_edges)}
for tag,lag in (("day",24),("week",168)):
 q=origin[:,None]-(lag+np.arange(25,0,-1))[None,:]*H
 k,avail=B["exact"](c,q)
 assert np.all(q<origin[:,None])
 vv=np.abs(np.diff(np.log(np.maximum(a[k,3],1e-100)),axis=1))
 s=vv.sum(1)
 hh=(vv**2).sum(1)/np.maximum(s**2,1e-100)
 ready &= avail.all(1)&(s>0)
 states[tag]=3*X+np.digitize(hh,hh_edges)
fit &=ready
side=(p>thr).astype(np.int64)
states={k:2*z+side for k,z in states.items()}
R=y.astype(float)-p
def walk(ix,state,R,online):
 C=np.full(18,50.);S=np.zeros(18)
 np.add.at(C,state[fit],1)
 np.add.at(S,state[fit],R[fit])
 P=[];prev=-1
 for j in ix:
  assert prev<=origin[j]
  k=state[j]
  P.append(np.clip(p[j]+.5*S[k]/C[k],0,1))
  if online: C[k]+=1;S[k]+=R[j]
  prev=t[j]
 return np.array(P)
out={}
for mi,(lo,hi) in enumerate(((start,cut),(cut,end))):
 ix=np.flatnonzero(ready&(origin>=lo)&(t<hi)); assert len(ix)==17519
 u=y[ix];cut_ok=(p[ix]>thr[ix])==u
 g=np.unique((origin[ix]-lo)//(7*24*H),return_inverse=True)[1]
 rng=np.random.default_rng(20261216+mi)
 samples=rng.integers(g.max()+1,size=(4000,g.max()+1))
 f=lambda x: np.bincount(g,weights=x)[samples].sum(1)
 nu,nd=f(u),f(~u)
 alt=R.copy();j=len(ix)//2;alt[ix[j:]]=-alt[ix[j:]]
 probs={"CUT":p[ix]}
 for k,z0 in states.items():
  for on in (False,True):
   P=walk(ix,z0,R,on)
   np.testing.assert_equal(P[:j+1],walk(ix,z0,alt,on)[:j+1])
   probs[k+("_online" if on else "_frozen")]=P
 report={}
 for k,P in probs.items():
  pred=P>thr[ix]; hit=pred==u; d0=hit.astype(int)-cut_ok
  ci=50*(f(d0*u)/nu+f(d0*~u)/nd)
  report[k]=dict(ba=float(50*(hit[u].mean()+hit[~u].mean())),Brier=float(((P-u)**2).mean()),repairs=int((d0>0).sum()),harms=int((d0<0).sum()),ci=np.quantile(ci,[.025,.975]).tolist(),pred_up=int(pred.sum()))
 out[str(mi+1)]=dict(n=len(ix),blocks=int(g.max()+1),results=report)
print(json.dumps(dict(train=int(fit.sum()),test=out),indent=2,allow_nan=False))
