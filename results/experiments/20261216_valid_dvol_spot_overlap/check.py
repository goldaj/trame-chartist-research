from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
loader,panel=sys.argv[1:]
b=Path(loader).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
raw=Path(panel).read_bytes()
assert sha256(raw).hexdigest()=="ac174949d8eada40004f509a11039b0141f1e09c10c09a3e35d2f962c89f37d6"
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
v,l,d,rv,dr=series(0);w,L,D,_,_=series(24)
ready=v&w
def corr(x,y):
    if len(x)<3: return None
    x=B["ranks"](x,x);y=B["ranks"](y,y)
    return float(np.corrcoef(x,y)[0,1]) if x.std()>0 and y.std()>0 else None
def summarize(s):
    v0=ready&s
    assert v0.any()
    key=lambda x,y:corr(x[v0],y[v0])
    ns=v0&(d!=0)&(dr!=0)
    return dict(n=int(v0.sum()),same_sign_pct=float(100*(np.sign(d[ns])==np.sign(dr[ns])).mean()) if ns.any() else None,
      sign_n=int(ns.sum()),rank_level=key(l,rv),rank_delta=key(d,dr),
      stale_rank_level=key(L,rv),stale_rank_delta=key(D,dr))
month=orig.astype("datetime64[s]").astype("datetime64[M]")
mid=orig%(24*H)==0
out=dict(sourceRows=len(dt),
 coverage={name:dict(default=int((s&v).sum()),extra_delay=int((s&w).sum()),matched=int((s&ready).sum())) for name,s in [("hour",np.ones(len(orig),bool)),("midnight",mid)]},
 all_hour=summarize(np.ones(len(orig),bool)),all_midnight=summarize(mid),
 month_hour={str(k):summarize(month==k) for k in np.unique(month[ready])},
 month_midnight={str(k):summarize((month==k)&mid) for k in np.unique(month[ready&mid])})
print(json.dumps(out,indent=2,allow_nan=False))
