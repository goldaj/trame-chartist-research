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
def contexts(Y):
 Z=np.median(Y[:,:,:-1],axis=2)
 return {"flat":np.zeros(Y.shape[1],int),**{f"{typ}_{ix}":np.digitize(val[ix],threshold[:,ix]) for typ,val,threshold in (("scale",Z,cut),("last",Y[:,:,-2],q)) for ix in (0,1)}}
def sc0(target,ctx):
 K=np.ones((4,4))
 np.add.at(K,(ctx,np.digitize(X[target,:,-1],q[:,target])),1)
 return (K/K.sum(1,keepdims=True))
tr=contexts(X)
out={}
for yr in (2020,2021):
 t,z,sha=data[yr];ctx=contexts(z);g=t.astype("datetime64[s]").astype("datetime64[D]")
 M=np.array([g==v for v in np.unique(g)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));den=M.sum(1)[I].sum(1)
 tab={}
 for i in (0,1):
  y=np.digitize(z[i,:,-1],q[:,i]);n=len(y)
  P={name:sc0(i,cr)[ctx[name]] for name,cr in tr.items()}
  ref=P[f"last_{i}"].argmax(1)==y
  row={}
  for k,p in P.items():
   hit=p.argmax(1)==y;diff=hit.astype(int)-ref
   row[k]=dict(acc=float(100*hit.mean()),ba=float(25*sum(hit[y==v].mean() for v in range(4))),logloss=float(-np.log(p[np.arange(n),y]).mean()),
    ci_vs_own_last=np.quantile(100*(M@diff)[I].sum(1)/den,[.025,.975]).tolist(),n_match=int(hit.sum()))
  tab[str(i)]=row
 out[yr]=dict(n=len(t),tab=tab)
print(json.dumps(dict(train_n=X.shape[1], train_by_year={y:len(data[y][0]) for y in (2017,2018,2019)},pins={k:v[2] for k,v in data.items()},out=out),indent=2))
