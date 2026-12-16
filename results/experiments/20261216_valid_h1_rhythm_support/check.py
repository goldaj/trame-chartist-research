from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
H=3600
ep=lambda s:int(np.datetime64(s,"s").astype("int64"))
start,end=map(ep,("2017-01-01","2022-01-01"))
c,a=B["read"]("H1",Path("input"),H); before=c<end;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
assert np.all(np.diff(c)>0)
v=np.log(a[:,3])
assert np.isfinite(v).all()
moves=np.r_[0,np.abs(np.diff(v))]
W=np.lib.stride_tricks.sliding_window_view(moves,25)
P=np.lib.stride_tricks.sliding_window_view(c,26)
ok=np.r_[np.zeros(25,bool),(np.diff(P,axis=1)==H).all(1)]
scale=np.r_[np.zeros(24),np.median(W[:,:24],axis=1)]
assert len(scale)==len(c)
origin=np.arange(start,end,H)
assert len(origin)==43824
seg=np.cumsum(np.r_[False,np.diff(c)!=H])
ci,has=B["exact"](c,origin-H)
Y=origin.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
out={}
for factor in (1.5,2.,3.):
 index=np.flatnonzero(ok&(scale>0)&(moves>factor*scale))
 ev=c[index];ii=np.searchsorted(ev,origin,side="left")-1
 idx=index[np.maximum(0,(ii[:,None]-np.arange(6,-1,-1)[None,:]))]
 evs=c[idx];lags=np.diff(evs,axis=1)//H;age=(origin-evs[:,0])//H
 base=(ii>=6)&has&(seg[idx[:,0]]==seg[ci])&(evs[:,-1]<origin)
 c1=np.sign(lags@np.arange(-5,6,2)).astype(int)
 c2=np.sign(np.median(lags[:,3:],axis=1)-np.median(lags[:,:3],axis=1)).astype(int)
 c3=np.sign(lags[:,-1]-np.median(lags,axis=1)).astype(int)
 code=9*(c1+1)+3*(c2+1)+(c3+1)
 for age_limit in (48,72,120):
  yes=base&(age<=age_limit)
  seen=set(code[yes&(Y==2017)].tolist())
  unseen=yes&(Y>=2018)&~np.isin(code,list(seen))
  out[f"{factor}_{age_limit}"]={"coverage":int(yes.sum()),"total":len(origin),"seen_train_codes":len(seen),"test_unseen":int(unseen.sum()),"state_counts":np.bincount(code[yes],minlength=27).tolist(),"years":{str(year):dict(n=int((Y==year).sum()),coverage=int((yes&(Y==year)).sum())) for year in range(2017,2022)}}
print(json.dumps(dict(H1_pin=B["PIN"],results=out),indent=2))
