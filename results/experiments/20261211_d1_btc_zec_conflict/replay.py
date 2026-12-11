import csv,io,json,sys,zipfile,hashlib
from bisect import bisect_right
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
PINS20={"2020-01":"04fbe3b34a9a452331f5416a42dee91c2b79a5e698238a5cc1ed6358124f66ec","2020-02":"9db537ef702d764114fb7b329c389345d6ce614f7a79de3dc77cf2a6ed65103b","2020-03":"25e887a10ad2ee4785f43d19b530562aca1a496307599541f1a39e305822d7f8","2020-04":"1deff1a161e28f450d5a39375acd7cdcc3ea237ab68f471c44be455adc2c3d0b","2020-05":"e3151fe77ca0aab175baa2ca072d07c2ce70611c0a4c48ce8ce275ef254a1b22","2020-06":"c12c07062936adb59dc166a1ff519e1910d133cbc6e16c91564b0707e625269b","2020-07":"0be2dacaee60c6bb24724c23896c192728d79fb553d8f770d948c4c19e18072d","2020-08":"f752e217031f31dab0d67aaa1ff3ad5a58ff0b63a1fd0d975427f21b22c7fdd3","2020-09":"e33ead3edf4b0011baa885c672b774c18f816e8285dcc86ac07e1f3ebf716d4a","2020-10":"14c6cd966101a6a965368c659c767272c4db8c45e920badc2c86f2b008683fe6","2020-11":"f6b7d60cd65282d4db48645e3f84a7ac0469d70b40c5efe503c1aa0797e81921","2020-12":"f5977cfec18e385e62708c6f75d90bb68a1dc9b4feba4395f0edf66e177f7067"}
PINS21={"2021-01":"984ff46e882f7fd89c040d6c8829369b56c112f18f986f5a20a5b6377502ae94","2021-02":"570a30ac98592a40a0984b4a67ff4c89556701244003edd2d30f9a0ba745d225","2021-03":"f5da78d1cb8fd1465c07dc6cdd0c2d41c72d8a47eda8a4be7f06c62db57bd280","2021-04":"20bc6bcfb32e7ad1b175008e5012d48aab75a38d4b0ba22493448efec8040beb","2021-05":"243a5460b05017ae6a1c2acbaca34a181f5cf82c6822cfa14e0d196c27cab919","2021-06":"1d45912e4ec26839c43cb7ca5f6c00b69d6b2b747d6e4e217ffebb81284761bf","2021-07":"be94597f70ffda51f7206dd0b795b542cac1b5e10cb5176d28e4fa6fd46218de","2021-08":"edaa188b4223443135dff7be131d1357592961e26e0fe8c7ab96d4823d6cfdf3","2021-09":"27ccd8b62e3a75b06ace20f68cc54652c190455cf74096d14436856db7db1caf","2021-10":"ba8717c1aca8a7d4490480fc9eca5ed0ebe0b1a6a8ade3dc78eaeeb5fbf59772"}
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

from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read as btc_read
def complete_days(data):
 result={k:data[k] for k in sorted(data) if k%86400==0 and all(k-j*3600 in data for j in range(24))}
 # Independent grouping by date of the hour ending at t (exact UTC midnight belongs to the previous day).
 groups={}
 for t,v in data.items():groups.setdefault((t-1)//86400,[]).append((t,v))
 verify={max(a)[0]:max(a)[1] for a in groups.values() if len(a)==24}
 assert verify==result
 return result
assert complete_days({t:t for t in range(3600,90001,3600)})=={86400:86400}
assert complete_days({t:t for t in range(7200,90001,3600)})=={}
def main():
 global PINS
 z={}
 for PINS,root in [(PINS20,sys.argv[1]),(PINS21,sys.argv[2])]:
  data,_=read(Path(root))
  for t,p in data.items():
   assert t//1000 not in z
   z[t//1000]=p
 step=tr.DAY
 z=complete_days(z)
 f=Path("input");assert hashlib.sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 ht,hx=btc_read("H1",f,tr.H1)
 bt=complete_days({int(t):float(x) for t,x in zip(ht,hx[:,3])})
 d,ref=tr.daily_record(Path("."),38);t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
 assert ref=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b" and len(t)==1826 and t.max()<tr.END
 base=q>p
 def sign_window(data,end):
  points=[data.get(end-step*k) for k in range(7)]
  if any(p is None for p in points):return None
  return ((points[0]>points[2])-(points[0]<points[2]), (points[0]>points[6])-(points[0]<points[6]))
 rows=[]
 for i,close in enumerate(t):
  o=int(close)-step;end=o-step
  b,z0,z3=(sign_window(x,t) for x,t in ((bt,end),(z,end),(z,end-3*step)))
  if None in (b,z0,z3):continue
  assert bool(y[i])==(bt[close]>bt[o])
  gate=b[0]*b[1]<0;c=bool(base[i])
  arm=lambda z:c if not (gate and z[0]*z[1]>0) else z[0]>0
  rows.append((i,gate,c,b[1]>0 if gate else c,arm(z0),arm(z3)))
 i,g,c0,b,z0,z3=map(np.asarray,zip(*rows));yy=y[i]
 months=t[i].astype("datetime64[s]").astype("datetime64[M]");years=months.astype("datetime64[Y]").astype(str)
 def stats(q,y0,base0):
  raw={}
  for k,v in q.items():
   raw[k]={"ba":float(.5*(v[y0].mean()+(~v[~y0]).mean())),
    "changed":int((v!=base0).sum()),"fixes":int(((v==y0)&(base0!=y0)).sum()),
    "harms":int(((v!=y0)&(base0==y0)).sum())}
  return raw
 arms={"twin":c0,"btc6":b,"zec_now":z0,"zec_lag3":z3}
 out={}
 for k,m in [(yr,years==yr) for yr in np.unique(years)]+[("matched",np.ones(len(i),bool))]:
  out[k]=dict(n=int(m.sum()),gates=int(g[m].sum()),scores=stats({k:x[m] for k,x in arms.items()},yy[m],c0[m]))
 allarms={}
 for k,a in arms.items():
  copy=base.copy();copy[i]=a;allarms[k]=copy
 out["full"]=dict(n=len(t),scores=stats(allarms,y,base))
 return out
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
