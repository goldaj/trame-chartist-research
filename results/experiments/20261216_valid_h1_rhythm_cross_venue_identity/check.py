import json,sys
from hashlib import sha1,sha256
from pathlib import Path
import numpy as np
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
c,a=B["read"]("H1",Path("input"),3600);keep=c<int(np.datetime64("2022-01-01","s").astype("int64"));c=c[keep];a=a[keep]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
import csv,zipfile,io
root=Path(sys.argv[2])
def ts(s):return int(np.datetime64(s,"s").astype("int64"))
def bn(year):
 p=root/f"BTCUSDT-1m-{year}-11.zip"
 expected=Path(str(p)+".CHECKSUM").read_text().split()[0]
 assert sha256(p.read_bytes()).hexdigest()==expected
 m={}
 prev=-1
 with zipfile.ZipFile(p) as z, z.open(p.stem+".csv") as f:
  for row in csv.reader(io.TextIOWrapper(f)):
   op=int(row[0]);cl=int(row[6])
   assert op%60000==0 and cl-op==59999 and op>prev;prev=op
   assert 1000*ts(f"{year}-11-01")<=op<1000*ts(f"{year}-12-01")
   k=op//3600000
   m.setdefault(k,[]).append((op,float(row[4])))
 out={3600*(k+1):bar[-1][1] for k,bar in m.items() if len(bar)==60 and bar[0][0]==k*3600000 and bar[-1][0]==k*3600000+59*60000}
 return out,expected
H=3600
def encode(c,p,origin):
 assert np.isfinite(p).all() and (p>0).all()
 moves=np.r_[0,np.abs(np.diff(np.log(p)))]
 W=np.lib.stride_tricks.sliding_window_view(moves,25)
 full=np.lib.stride_tricks.sliding_window_view(c,26)
 ok=np.r_[np.zeros(25,bool),(np.diff(full,axis=1)==H).all(1)]
 scale=np.r_[np.zeros(24),np.median(W[:,:24],axis=1)]
 idx=np.flatnonzero(ok&(scale>0)&(moves>1.5*scale))
 ev=c[idx]
 seg=np.cumsum(np.r_[False,np.diff(c)!=H])
 j,has=B["exact"](c,origin-H)
 ii=np.searchsorted(ev,origin,side="left")-1
 inds=idx[np.maximum(0,(ii[:,None]-np.arange(6,-1,-1)[None,:]))]
 times=c[inds]; lags=np.diff(times,axis=1)//H; age=(origin-times[:,0])//H
 valid=(ii>=6)&has&(seg[inds[:,0]]==seg[j])&(times[:,-1]<origin)&(age<=72)
 v1=np.sign(lags@np.arange(-5,6,2))
 v2=np.sign(np.median(lags[:,3:],axis=1)-np.median(lags[:,:3],axis=1))
 v3=np.sign(lags[:,-1]-np.median(lags,axis=1))
 return valid,np.stack((v1,v2,v3),axis=1),times,np.median(lags,axis=1)
res={}
for year in (2017,2018,2019,2020,2021):
 d0=ts(f"{year}-11-01");d1=ts(f"{year}-12-01");t=np.arange(d0+H,d1,H)
 z,pin=bn(year);dt=np.array(sorted(z),dtype=np.int64);vv=np.array([z[a] for a in dt])
 cand=(c>d0)&(c<=d1)
 A=encode(c[cand],a[cand,3],t);B0=encode(dt,vv,t);B1=encode(dt,vv,t-24*H)
 same=A[0]&B0[0];paired=same&B1[0]
 assert np.all(t[paired]<ts("2022-01-01"))
 agree=lambda l,r,m:float(np.mean(np.all(l[m]==r[m],axis=1)))
 def stats(m,x):
  match=A[1][m]==x[1][m]
  ats=A[2][m];bts=x[2][m]
  inter=(ats[:,:,None]==bts[:,None,:]).any(2).sum(1)
  return dict(n=int(m.sum()),token=float(match.all(1).mean()),fields=match.mean(0).tolist(),latest=float((ats[:,-1]==bts[:,-1]).mean()),exact_seven=float((ats==bts).all(1).mean()),mean_jaccard=float((inter/(14-inter)).mean()),same_median=float((A[3][m]==x[3][m]).mean()))
 res[year]=dict(all_same=stats(same,B0),paired_same=stats(paired,B0),paired_delayed=stats(paired,B1),binance_sha=pin)
print(json.dumps(res,indent=2))
