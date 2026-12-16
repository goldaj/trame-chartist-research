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
def window(year):
 sep=ts(f"{year}-11-01");end=ts(f"{year}-12-01")
 t=np.arange(sep+26*3600,end,3600)
 k=t[:,None]-np.arange(25,-1,-1)[None,:]*3600
 bi,pin=bn(year)
 bp=np.array([bi.get(int(v),np.nan) for v in k.flat]).reshape(k.shape)
 j,exists=B["exact"](c,k)
 sp=a[j,3]
 alive=exists.all(1)&np.isfinite(bp).all(1)&np.isfinite(sp).all(1)
 amps=np.stack((np.abs(np.diff(np.log(sp[alive]),axis=1)),np.abs(np.diff(np.log(bp[alive]),axis=1))))
 assert (k[alive,:-1]<t[alive,None]).all()
 return t[alive],amps,pin
data={yr:window(yr) for yr in (2017,2018,2019,2020,2021)}
X=np.concatenate([data[yr][1] for yr in (2017,2018,2019)],axis=1)
assert X.shape[2]==25 and all(len(data[y][0])>0 for y in data)
q=np.quantile(X[:,:,-1],[.25,.5,.75],axis=1)
T=np.median(X[:,:,:-1],axis=2)
cut=np.quantile(T,[1/3,2/3],axis=1)
edges=np.arange(-12,12.001,.125)
mid=np.exp2((edges[:-1]+edges[1:])/2)
out={}
assert X.shape[1]==1994
for yr in (2020,2021):
 t,z,sha=data[yr]
 assert len(t)=={2020:677,2021:694}[yr]
 cur=np.median(z[:,:,:-1],axis=2)
 assert np.all(cur>0) and np.all(T>0)
 packs={}
 days=t//86400
 M=np.array([days==d for d in np.unique(days)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 for i in (0,1):
  y=np.digitize(z[i,:,-1],q[:,i]); trainy=np.digitize(X[i,:,-1],q[:,i]); rows={}
  for k in (0,1):
   tc=np.digitize(T[k],cut[:,k]); mc=np.digitize(cur[k],cut[:,k])
   cnt=np.full((3,4),.5)
   np.add.at(cnt,(tc,trainy),1)
   D=(cnt/cnt.sum(1,keepdims=True))[mc]
   x=np.maximum(X[i,:,-1]/T[k],2.**-12)
   hb=np.clip(np.searchsorted(edges,np.log2(x),side="right")-1,0,len(mid)-1)
   C=np.r_[0,np.cumsum(np.bincount(hb,minlength=len(mid)))]
   splits=np.searchsorted(mid,q[:,i][None,:]/cur[k,:,None],side="left")
   U=np.diff(np.c_[np.zeros(len(t)),C[splits],np.full(len(t),C[-1])],axis=1)+.5
   R=U/U.sum(1,keepdims=True)
   losses={}; rr={}
   for tag,P in (("direct",D),("ratio",R)):
    ya=P.argmax(1); ok=ya==y; loss=-np.log(P[np.arange(len(y)),y]); losses[tag]=loss
    rr[tag]=dict(exact_pct=float(100*ok.mean()),balanced_amp_pct=float(100*np.mean([ok[y==j].mean() for j in range(4)])),counts=np.bincount(ya,minlength=4).tolist(),loss=float(loss.mean()))
   delta=losses["ratio"]-losses["direct"]
   rr["gain_ci_ratio_minus_direct"]=np.quantile((M@delta)[I].sum(1)/den,[.025,.975]).tolist()
   rows[k]=rr
  packs[i]=rows
 out[yr]=dict(n=len(t),targets=packs)
print(json.dumps(out,indent=2))
