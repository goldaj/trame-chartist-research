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

t=c[c>=ep("2014-01-01")]
origin=t-H
q=origin[:,None]-np.arange(49,0,-1)[None,:]*H
ix,present=B["exact"](c,q)
ij,xp=B["exact"](c,np.c_[origin,t])
d=np.abs(np.diff(np.log(np.maximum(a[ix,3],1e-100)),axis=1))
last=d[:,24:];med=np.median(last,axis=1);old=np.median(d[:,:24],axis=1)
ready=xp.all(1)&present.all(1)&(med>0)&(old>0)
amp=np.abs(np.diff(np.log(a[ij,3]),axis=1)[:,0]);sc=amp/np.maximum(med,1e-100)
ref=ready&(t>=ep("2017-01-01"))&(t<start)
assert ref.sum()==8760
E=np.quantile(sc[ref],[.25,.5,.75]);np.testing.assert_allclose(E,[.4446092328300454,.9840109579036515,1.851594537347925],atol=1e-9)
Y=np.digitize(sc,E);X=np.digitize(med/np.maximum(old,1e-100),[.8,1.25])
HH=(last**2).sum(1)/np.maximum(last.sum(1)**2,1e-100)
G=3*X+np.digitize(HH,np.quantile(HH[ref],[1/3,2/3]))
Z=np.c_[np.log(np.maximum(med,1e-100)/np.maximum(old,1e-100)),np.log(np.maximum(HH,1e-100))]
Z=np.c_[np.ones(len(t)),np.clip((Z-Z[ref].mean(0))/np.maximum(Z[ref].std(0),1e-100),-4,4)]
train2016=np.flatnonzero(ready&(t>=ep("2016-01-01"))&(t<ep("2017-01-01")))[-int(ref.sum()):]
assert len(train2016)==int(ref.sum())
train={"2017":np.flatnonzero(ref),"2016_same_n":train2016,"2014_17":np.flatnonzero(ready&(t<start))}
sig=lambda x:1/(1+np.exp(-np.clip(x,-40,40)))
def models(F,ix):
 C=np.ones((9,4));np.add.at(C,(G[F],Y[F]),1)
 P=C[G[ix]]/C[G[ix]].sum(1,keepdims=True)
 u0=Y[F,None]<=np.arange(3)[None,:];V=np.zeros((3,3))
 zz=Z[F]
 for _ in range(300):
  grad=zz.T@(sig(zz@V)-u0)/len(F)
  grad[1:]+=.01*V[1:];V-=.1*grad
 Q=np.diff(np.c_[np.zeros(len(ix)),np.sort(sig(Z[ix]@V),axis=1),np.ones(len(ix))],axis=1)
 return {"hist":P,"linear":Q}
tt,hh,yy,pp,th0,ttest,ok0,tr0,F0,amp0,ao0=B["load_all"]("H1",c,a)
jt,ht=B["exact"](tt,t)
common=ht&ok0[jt]&ao0[jt]

res=dict(train={k:len(v) for k,v in train.items()},test={})
def mix(P,Y,ix,w):
 defects=((P.cumsum(2)[:,:,:3]-(Y[ix,None,None]<=np.arange(3)[None,None,:]))**2).mean(2)
 cum=np.c_[np.zeros(3),defects.T.cumsum(1)]
 left=np.searchsorted(t[ix],origin[ix]-(w-1)*H,side="left")
 right=np.searchsorted(t[ix],origin[ix],side="right")
 assert (right<=np.arange(len(ix))).all()
 avg=((cum[:,right]-cum[:,left])/np.maximum(right-left,1)[None,:]).T
 x=np.exp(-16*(avg-avg.min(1,keepdims=True)))
 alpha=x/x.sum(1,keepdims=True)
 return (P*alpha[:,:,None]).sum(1),alpha
for mi,(lo,hi) in enumerate(((start,cut),(cut,end))):
 ix=np.flatnonzero(ready&common&(origin>=lo)&(t<hi));assert len(ix)==17519
 allP={name:models(F,ix) for name,F in train.items()}
 ent={};target=Y[ix];real=target[:,None]<=np.arange(3)[None,:]
 groups=np.unique((origin[ix]-lo)//(7*24*H),return_inverse=True)[1]
 J=np.random.default_rng(20261216+mi).integers(groups.max()+1,size=(4000,groups.max()+1));N=np.bincount(groups)[J].sum(1)
 for branch in ("hist","linear"):
  P=np.stack([m[branch] for m in allP.values()],axis=1)
  ref=P.mean(1);ref_b=((ref.cumsum(1)[:,:3]-real)**2).mean(1)
  def score(prob):
   b=((prob.cumsum(1)[:,:3]-real)**2).mean(1)
   null=np.bincount(groups,weights=b-ref_b)[J].sum(1)/N
   return dict(Brier=float(b.mean()),exact=float((prob.argmax(1)==target).mean()),delta_ci=np.quantile(null,[.025,.975]).tolist())
  out={"uniform":score(ref),**{name:score(P[:,i]) for i,name in enumerate(allP)}}
  eps=Y.copy();mid=len(ix)//2;eps[ix[mid:]]=(eps[ix[mid:]]+1)%4
  for w in (24,720):
   Q,alpha=mix(P,Y,ix,w)
   np.testing.assert_equal(Q[:mid+1],mix(P,eps,ix,w)[0][:mid+1])
   out[f"mix{w}"]=dict(**score(Q),mean_weight=alpha.mean(0).tolist())
  ent[branch]=out
 res["test"][str(mi+1)]=dict(n=len(ix),result=ent)
print(json.dumps(res,indent=2,allow_nan=False))
