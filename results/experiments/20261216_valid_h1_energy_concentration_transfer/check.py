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
def window(year):
 sep=ts(f"{year}-11-01");end=ts(f"{year}-12-01")
 t=np.arange(sep+51*H,end,H); k=t[:,None]-np.arange(50,-1,-1)[None,:]*H
 bi,pin=bn(year); bp=np.array([bi.get(int(v),np.nan) for v in k.flat]).reshape(k.shape)
 j,exists=B["exact"](c,k);sp=a[j,3]
 alive=exists.all(1)&np.isfinite(bp).all(1)&np.isfinite(sp).all(1)&(bp>0).all(1)&(sp>0).all(1)
 d=np.stack((np.abs(np.diff(np.log(sp[alive]),axis=1)),np.abs(np.diff(np.log(bp[alive]),axis=1))))
 med=np.median(d[:,:,24:48],axis=2);old=np.median(d[:,:,:24],axis=2)
 keep=((med>0)&(old>0)).all(0)
 t=t[alive][keep];d=d[:,keep];med=med[:,keep];old=old[:,keep]
 V=d[:,:,24:48];HH=(V**2).sum(2)/V.sum(2)**2
 assert t.min()-50*H>sep-1 and t.max()<end and V.shape[2]==24
 return t,d[:,:,-1]/med,np.digitize(med/old,[.8,1.25]),HH,pin
data={yr:window(yr) for yr in (2017,2018,2019,2020,2021)}
cat=lambda i:np.concatenate([data[yr][i] for yr in (2017,2018,2019)],axis=1)
train_amp,train_ratio,train_hh=map(cat,[1,2,3])
cut=np.quantile(train_hh,[1/3,2/3],axis=1).T
q=np.quantile(train_amp,[.25,.5,.75],axis=1).T
out={}
def walk(t,s,initial,ys,y,on):
 hist=np.ones((9,4));np.add.at(hist,(initial,ys),1)
 P=[];prev=-1
 for m,k in enumerate(t):
  assert prev<=k-H
  row=hist[s[m]]
  P.append(row/row.sum())
  if on:hist[s[m],y[m]]+=1
  prev=k
 return np.array(P)
for year in (2020,2021):
 t,z,ratio,HH,pin=data[year]; allrows={}
 g0=(t-ts(f"{year}-11-01"))//(7*86400)
 g=np.unique(g0,return_inverse=True)[1]
 rng=np.random.default_rng(20261216+year)
 J=rng.integers(g.max()+1,size=(4000,g.max()+1));N=np.bincount(g)[J].sum(1)
 for target in (0,1):
  y=np.digitize(z[target],q[target]);ys=np.digitize(train_amp[target],q[target]);U=y[:,None]<=np.arange(3)[None,:]
  for source in (0,1):
   C=3*ratio[source]+np.digitize(HH[source],cut[source]);T=3*train_ratio[source]+np.digitize(train_hh[source],cut[source])
   for on in (False,True):
    p=walk(t,ratio[source],train_ratio[source],ys,y,on); v=walk(t,C,T,ys,y,on)
    losses=lambda p:((p.cumsum(1)[:,:3]-U)**2).mean(1)
    pb,vb=losses(p),losses(v)
    ci=np.quantile(np.bincount(g,weights=vb-pb)[J].sum(1)/N,[.025,.975])
    tn, sn=["bitstamp","binance"][target],["bitstamp","binance"][source]
    allrows[tn+"_from_"+sn+("_online" if on else "_frozen")]=dict(exact_ratio=float((p.argmax(1)==y).mean()),exact_concentration=float((v.argmax(1)==y).mean()),brier_ratio=float(pb.mean()),brier_concentration=float(vb.mean()),delta_ci=ci.tolist())
 out[year]=dict(n=len(t),blocks=int(g.max()+1),rows=allrows)
print(json.dumps(dict(train_n=train_ratio.shape[1],archive_sha256={y:data[y][4] for y in data},results=out),indent=2))
