import csv,io,json,sys,zipfile,hashlib
from bisect import bisect_right
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
PINS={"2021-01":"984ff46e882f7fd89c040d6c8829369b56c112f18f986f5a20a5b6377502ae94","2021-02":"570a30ac98592a40a0984b4a67ff4c89556701244003edd2d30f9a0ba745d225","2021-03":"f5da78d1cb8fd1465c07dc6cdd0c2d41c72d8a47eda8a4be7f06c62db57bd280","2021-04":"20bc6bcfb32e7ad1b175008e5012d48aab75a38d4b0ba22493448efec8040beb","2021-05":"243a5460b05017ae6a1c2acbaca34a181f5cf82c6822cfa14e0d196c27cab919","2021-06":"1d45912e4ec26839c43cb7ca5f6c00b69d6b2b747d6e4e217ffebb81284761bf","2021-07":"be94597f70ffda51f7206dd0b795b542cac1b5e10cb5176d28e4fa6fd46218de","2021-08":"edaa188b4223443135dff7be131d1357592961e26e0fe8c7ab96d4823d6cfdf3","2021-09":"27ccd8b62e3a75b06ace20f68cc54652c190455cf74096d14436856db7db1caf","2021-10":"ba8717c1aca8a7d4490480fc9eca5ed0ebe0b1a6a8ade3dc78eaeeb5fbf59772"}
H=3600_000
def read(root):
 p={};bad=0
 for m,h in PINS.items():
  f=root/f"ZECUSDT-1h-{m}.zip"
  raw=f.read_bytes();assert hashlib.sha256(raw).hexdigest()==h
  with zipfile.ZipFile(io.BytesIO(raw)) as z:
   name=f.name[:-4]+".csv";assert z.namelist()==[name] and z.getinfo(name).file_size<1_000_000
   with z.open(name) as fb:
    for row in csv.reader(io.TextIOWrapper(fb)):
     if not row:continue
     a=int(row[0]);e=a+H
     if a%H or int(row[6])!=e-1 or datetime.fromtimestamp(a/1000,timezone.utc).strftime("%Y-%m")!=m:
      bad+=1;continue
     v=float(row[4]);assert v>0 and e not in p
     p[e]=v
 return p,bad
def ema_marks(p):
 values=[]
 for k in sorted(p):
  if k%(4*H) or not all(k-j*H in p for j in range(4)):continue
  if values:
   fast=values[-1][1]+2/51*(p[k]-values[-1][1])
   slow=values[-1][2]+2/201*(p[k]-values[-1][2])
  else:fast=slow=p[k]
  values.append((k,fast,slow))
 return values
def call(p,marks,keys,o):
 end=o-H
 i=bisect_right(keys,end)-1
 if i<199:return None
 seq=[p.get(end-h*H) for h in range(8,-1,-1)]
 if any(x is None for x in seq):return None
 d=np.diff(np.log(seq));b=marks[i][1]>marks[i][2]
 last=np.sign(d[-1]);s6=np.sign(d[-6:].sum());s2=np.sign(d[-2:].sum())
 a=s6 if s6*s2>0 else (s2 if s6*s2<0 and abs(d[-2:].sum())>=.5*abs(d[-6:]).sum() else last)
 return (b,bool(last>0) if last else b,bool(a>0) if a else b)
def main(root):
 p,bad=read(root);marks=ema_marks(p);keys=[x[0] for x in marks]
 rows=[];tie=0;skips=0
 for o in sorted(p):
  pred=call(p,marks,keys,o)
  if pred is None or o+H not in p:skips+=1;continue
  if p[o]==p[o+H]:tie+=1;continue
  rows.append((o,p[o+H]>p[o],*pred))
 assert len(rows)>200
 o,y,em,lst,grammar=map(np.asarray,zip(*rows));m=o.astype("datetime64[ms]").astype("datetime64[M]")
 tests=np.random.default_rng(20261211).integers(len(np.unique(m)),size=(2000,len(np.unique(m))))
 def bal(conf):
  return .5*(conf[...,0]/conf[...,2]+conf[...,1]/conf[...,3])
 def counts(a,z):
  return [int((a&z).sum()),int((~a&~z).sum()),int(z.sum()),int((~z).sum())]
 def matrix(a):return np.array([counts(a[m==k],y[m==k]) for k in np.unique(m)])
 ref=matrix(em);scores={}
 for name,v in {"ema50_200_h4":em,"persistence_h1":lst,"braid":grammar}.items():
  a=matrix(v);delta=bal(a[tests].sum(1))-bal(ref[tests].sum(1))
  scores[name]=dict(ba=float(bal(a.sum(0))),delta_ci95=np.quantile(delta,[.025,.975]).tolist(),changes=int((v!=em).sum()),repairs=int(((v==y)&(em!=y)).sum()),new_errors=int(((v!=y)&(em==y)).sum()),
  months={str(k):{"n":int(a[j,2:].sum()),"ba":float(bal(a[j]))} for j,k in enumerate(np.unique(m))})
 k=int(o[len(o)//2]);p0={a:b for a,b in p.items() if a<k}
 m0=ema_marks(p0);assert call(p0,m0,[x[0] for x in m0],k)==call(p,marks,keys,k)
 return dict(n=len(rows),ties=tie,input_h1=len(p),dropped_for_hole_or_warmup=skips,quarantined=bad,pins=PINS,scores=scores,no_fit=True)
if __name__=="__main__":print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))
