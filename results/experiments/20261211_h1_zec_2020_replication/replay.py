import csv,io,json,sys,zipfile,hashlib
from bisect import bisect_right
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
PINS={"2020-01":"04fbe3b34a9a452331f5416a42dee91c2b79a5e698238a5cc1ed6358124f66ec","2020-02":"9db537ef702d764114fb7b329c389345d6ce614f7a79de3dc77cf2a6ed65103b","2020-03":"25e887a10ad2ee4785f43d19b530562aca1a496307599541f1a39e305822d7f8","2020-04":"1deff1a161e28f450d5a39375acd7cdcc3ea237ab68f471c44be455adc2c3d0b","2020-05":"e3151fe77ca0aab175baa2ca072d07c2ce70611c0a4c48ce8ce275ef254a1b22","2020-06":"c12c07062936adb59dc166a1ff519e1910d133cbc6e16c91564b0707e625269b","2020-07":"0be2dacaee60c6bb24724c23896c192728d79fb553d8f770d948c4c19e18072d","2020-08":"f752e217031f31dab0d67aaa1ff3ad5a58ff0b63a1fd0d975427f21b22c7fdd3","2020-09":"e33ead3edf4b0011baa885c672b774c18f816e8285dcc86ac07e1f3ebf716d4a","2020-10":"14c6cd966101a6a965368c659c767272c4db8c45e920badc2c86f2b008683fe6","2020-11":"f6b7d60cd65282d4db48645e3f84a7ac0469d70b40c5efe503c1aa0797e81921","2020-12":"f5977cfec18e385e62708c6f75d90bb68a1dc9b4feba4395f0edf66e177f7067"}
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
 for name,v in {"ema50_200_h4":em,"persistence_h1":lst,"braid":grammar,"inverse_persistence":~lst}.items():
  a=matrix(v);delta=bal(a[tests].sum(1))-bal(ref[tests].sum(1))
  scores[name]=dict(ba=float(bal(a.sum(0))),delta_ci95=np.quantile(delta,[.025,.975]).tolist(),changes=int((v!=em).sum()),repairs=int(((v==y)&(em!=y)).sum()),new_errors=int(((v!=y)&(em==y)).sum()),
  months={str(k):{"n":int(a[j,2:].sum()),"ba":float(bal(a[j]))} for j,k in enumerate(np.unique(m))})
 for month in np.unique(m):
  ii=np.flatnonzero(m==month)
  k=int(o[ii[len(ii)//2]]);p0={a:b for a,b in p.items() if a<k}
  m0=ema_marks(p0);assert call(p0,m0,[x[0] for x in m0],k)==call(p,marks,keys,k)
 return dict(n=len(rows),ties=tie,input_h1=len(p),dropped_for_hole_or_warmup=skips,quarantined=bad,pins=PINS,scores=scores,no_fit=True)
if __name__=="__main__":print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))
