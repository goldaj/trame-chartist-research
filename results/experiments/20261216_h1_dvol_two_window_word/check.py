from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
loader,panel=sys.argv[1:]
b=Path(loader).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
raw=Path(panel).read_bytes()
assert sha256(raw).hexdigest()=="e6097b1b892559035207009d3d4963c0616ccc44203e6a035a90ff9878d62378"
rows=np.array(json.loads(raw))
dt=(rows[:,0]/1000).astype("int64");dc=rows[:,4]
H=3600
ep=lambda d:int(np.datetime64(d,"s").astype("int64"))
start,end=ep("2021-04-01"),ep("2022-01-01")
assert np.all(dt%H==0) and np.all(np.diff(dt)>0) and np.all((dt>=start)&(dt+H<end))
assert np.isfinite(dc).all() and (dc>0).all()
c,a=B["read"]("H1",Path("input"),H); before=c<end;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
assert np.all(c%H==0)
orig=np.arange(start,end,H)
def series(extra):
    q=orig[:,None]-(2+extra+np.arange(48,-1,-1))[None,:]*H
    ix,ok=B["exact"](dt,q)
    z=np.log(dc[ix])
    qq=q+H
    bx,bok=B["exact"](c,qq)
    x=a[bx,3]
    assert np.all(q[:,-1]+H==orig-(1+extra)*H) and np.all(qq[:,-1]<orig)
    ready=ok.all(1)&bok.all(1)&np.isfinite(x).all(1)&(x>0).all(1)
    ret=np.diff(np.log(np.maximum(x,1e-100)),axis=1)
    now=np.sqrt(np.square(ret[:,24:]).sum(1));old=np.sqrt(np.square(ret[:,:24]).sum(1))
    return ready,z[:,-1],z[:,-1]-z[:,24],now,now-old
v,_,d,_,_=series(23);w,_,D,_,_=series(47)
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
assert h==H
origin=t-h
jo,seen=B["exact"](orig,origin)
q=origin[:,None]-np.arange(49,0,-1)[None,:]*H
ix,present=B["exact"](c,q)
dx=np.abs(np.diff(np.log(np.maximum(a[ix,3],1e-100)),axis=1))
med=np.median(dx[:,24:],axis=1);old=np.median(dx[:,:24],axis=1)
assert np.all(q[:,-1]==origin-H)
ready=ok&valid&seen&v[jo]&w[jo]&present.all(1)&(med>0)&(old>0)
fit=ready&(origin>=start)&(t<ep("2021-07-01"))
hold=ready&(origin>=ep("2021-10-01"))&(origin<ep("2021-12-01"))&(t<end)
assert not np.any(fit&hold) and np.all(t[fit]<origin[hold].min())
scale=amp/np.maximum(med,1e-100)
edges=np.quantile(scale[fit],[.25,.5,.75])
Y=np.digitize(scale,edges)
X=np.digitize(med/np.maximum(old,1e-100),[.8,1.25])
dvd=d[jo]>0;delayed=D[jo]>0
args={"global":np.zeros(len(t),int),"spot":X,"dvol":dvd.astype(int),"fusion":2*X+dvd,"delayed":2*X+delayed}
dvd=dvd.astype(int);delayed=delayed.astype(int)
args.update(word=4*X+2*dvd+delayed,reverse=4*X+2*delayed+dvd,pooled=3*X+dvd+delayed)
ix=np.flatnonzero(hold)
assert len(ix)==1367
for arm in ("spot","fusion","word","pooled"):
 assert np.all(args[arm]>=0)
def walk(z,y0,on):
 hist=np.ones((12,4))
 np.add.at(hist,(z[fit],y0[fit]),1)
 P=[]
 for i,where in enumerate(ix):
  n=hist[z[where]]
  P.append(n/n.sum())
  if on:
   if i+1<len(ix):assert t[where]<=origin[ix[i+1]]
   hist[z[where],y0[where]]+=1
 return np.array(P)
mut=Y.copy();mid=len(ix)//2;mut[ix[mid:]]=(mut[ix[mid:]]+1)%4
MS=origin[hold].astype("datetime64[s]").astype("datetime64[M]")
wk=(origin[hold]-MS.astype("datetime64[s]").astype("int64"))//(7*24*H)
G=MS.astype(int)*5+wk
Q=np.array([v0==G for v0 in np.unique(G)],int)
month=np.unique(G)//5
rng=np.random.default_rng(20261216)
pieces=[np.flatnonzero(month==k) for k in np.unique(month)]
I=np.concatenate([g[rng.integers(len(g),size=(4000,len(g)))] for g in pieces],axis=1)
den=(Q@np.ones(len(ix)))[I].sum(1)
P={}; out={}; target=Y[hold];real=target[:,None]<=np.arange(3)[None,:]
for k,z in args.items():
 for online in (False,True):
  a0=walk(z,Y,online);a1=walk(z,mut,online)
  np.testing.assert_equal(a0[:mid+1],a1[:mid+1])
  P[k+("_online" if online else "_frozen")]=a0
for suffix in ("_online","_frozen"):
 np.testing.assert_equal(P["word"+suffix],P["reverse"+suffix])
for k,a0 in P.items():
 e=(a0.cumsum(1)[:,:3]-real)**2
 z=k.split("_")[1]
 v0=P["spot_"+z];base=(v0.cumsum(1)[:,:3]-real)**2
 d0=e.mean(1)-base.mean(1);ci=(Q@d0)[I].sum(1)/den
 out[k]=dict(exact=float((a0.argmax(1)==target).mean()),ordinal_brier=float(e.mean()),logloss=float(-np.log(a0[np.arange(len(ix)),target]).mean()),brier_vs_spot_ci=np.quantile(ci,[.025,.975]).tolist(),changed_vs_spot=int((a0.argmax(1)!=v0.argmax(1)).sum()))
print(json.dumps(dict(train=int(fit.sum()),test=len(ix),blocks=len(Q),cut_ba=float(50*(((p[hold]>thr[hold])==y[hold])[y[hold]].mean()+((p[hold]>thr[hold])==y[hold])[~y[hold]].mean())),amplitude_edges=edges.tolist(),train_state_counts={k:np.bincount(v0[fit]).tolist() for k,v0 in args.items()},states=np.bincount(target,minlength=4).tolist(),scores=out),indent=2,allow_nan=False))
