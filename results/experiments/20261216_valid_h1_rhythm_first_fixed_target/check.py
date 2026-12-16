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
moves=np.r_[0,np.abs(np.diff(np.log(a[:,3])))]
W=np.lib.stride_tricks.sliding_window_view(moves,25)
P=np.lib.stride_tricks.sliding_window_view(c,26)
ok_ev=np.r_[np.zeros(25,bool),(np.diff(P,axis=1)==H).all(1)]
scale_ev=np.r_[np.zeros(24),np.median(W[:,:24],axis=1)]
ev_idx=np.flatnonzero(ok_ev&(scale_ev>0)&(moves>1.5*scale_ev))
ev=c[ev_idx];ii=np.searchsorted(ev,origin,side="left")-1
last7=ev_idx[np.maximum(0,(ii[:,None]-np.arange(6,-1,-1)[None,:]))]
times=c[last7];lags=np.diff(times,axis=1)//H; seg=np.cumsum(np.r_[False,np.diff(c)!=H])
ci,has=B["exact"](c,origin-H)
valid_rhythm=(ii>=6)&has&(seg[last7[:,0]]==seg[ci])&(times[:,-1]<origin)&(origin-times[:,0]<=72*H)
assert valid_rhythm[ready].all()
def codes(w):
 return (9*(np.sign(w@np.arange(-5,6,2))+1)+3*(np.sign(np.median(w[:,3:],1)-np.median(w[:,:3],1))+1)+(np.sign(w[:,-1]-np.median(w,1))+1)).astype(int)
median=np.median(lags,axis=1)
models={"ratio":X,"rhythm":27*X+codes(lags),"rotated":27*X+codes(np.roll(lags,1,axis=1)),
        "pace":3*X+np.digitize(median,np.quantile(median[fit],[1/3,2/3]))}
rr=y.astype(float)-p
def walk(rows,st,label,residual,online):
 j=(2*st+(p>thr)).astype(int)
 A=np.ones((81,4));C=np.full(162,50.);S=np.zeros(162)
 np.add.at(A,(st[fit],label[fit]),1)
 np.add.at(C,j[fit],1);np.add.at(S,j[fit],residual[fit])
 prev=-1; Q=[];D=[]
 for k in rows:
  assert prev<=origin[k]
  u=A[st[k]]; Q.append(u/u.sum())
  D.append(np.clip(p[k]+.5*S[j[k]]/C[j[k]],0,1))
  if online:A[st[k],label[k]]+=1;C[j[k]]+=1;S[j[k]]+=residual[k]
  prev=t[k]
 return np.array(Q),np.array(D)
out={}
for mi,(lo,hi) in enumerate(((start,cut),(cut,end))):
 ix=np.flatnonzero(ready&(origin>=lo)&(t<hi));assert len(ix)==17519
 T=Y[ix]; U=T[:,None]<=np.arange(3)[None,:]; truth=y[ix]; C=(p[ix]>thr[ix])==truth
 g=np.unique((origin[ix]-lo)//(7*24*H),return_inverse=True)[1]
 rng=np.random.default_rng(20261216+mi)
 J=rng.integers(g.max()+1,size=(4000,g.max()+1))
 N=np.bincount(g)[J].sum(1)
 B0=50*(C[truth].mean()+C[~truth].mean());results={}
 for on in (False,True):
  probs={k:walk(ix,s,Y,rr,on) for k,s in models.items()}
  alt=Y.copy();r0=rr.copy();mid=len(ix)//2;alt[ix[mid:]]=(alt[ix[mid:]]+1)%4;r0[ix[mid:]]=-r0[ix[mid:]]
  for k,(A,D) in probs.items():
   V,W=walk(ix,models[k],alt,r0,on)
   np.testing.assert_equal(A[:mid+1],V[:mid+1]);np.testing.assert_equal(D[:mid+1],W[:mid+1])
   E=((A.cumsum(1)[:,:3]-U)**2).mean(1)
   E0=((probs["ratio"][0].cumsum(1)[:,:3]-U)**2).mean(1)
   err=np.bincount(g,weights=E-E0)[J].sum(1)/N
   D1=(D>thr[ix])==truth; delta=D1.astype(int)-C
   results[k+("_online" if on else "_frozen")]=dict(exact=float((A.argmax(1)==T).mean()),ordinal_brier=float(E.mean()),delta_brier_ci=np.quantile(err,[.025,.975]).tolist(),ba=float(50*(D1[truth].mean()+D1[~truth].mean())),repair=int((delta>0).sum()),harm=int((delta<0).sum()))
 out[str(mi+1)]=dict(n=len(ix),base=C.mean(),CUT_ba=B0,results=results)
print(json.dumps(dict(train=int(fit.sum()),results=out),indent=2))
