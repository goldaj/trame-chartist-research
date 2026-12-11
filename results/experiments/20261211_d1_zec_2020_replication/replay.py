import csv,io,json,sys,zipfile,hashlib
from bisect import bisect_right
from pathlib import Path
from datetime import datetime,timezone
import numpy as np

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

DAY=24*H
def daily(h):
 return {k:h[k] for k in sorted(h) if k%DAY==0 and all(k-j*H in h for j in range(24))}
def make(p):
 marks=[]
 for t,p0 in p.items():
  if marks:
   _,a,b=marks[-1]
   a=a+2/51*(p0-a);b=b+2/201*(p0-b)
  else:a=b=p0
  marks.append((t,a,b))
 return marks
def pred(p,marks,keys,o):
 end=o-DAY
 i=bisect_right(keys,end)-1
 if i<199:return None
 seq=[p.get(end-h*DAY) for h in range(8,-1,-1)]
 if any(x is None for x in seq):return None
 x=np.diff(np.log(seq));b=marks[i][1]>marks[i][2]
 last=np.sign(x[-1]);s6=np.sign(x[-6:].sum());s2=np.sign(x[-2:].sum())
 a=s6 if s6*s2>0 else (s2 if s6*s2<0 and abs(x[-2:].sum())>=.5*abs(x[-6:]).sum() else last)
 return (b,bool(last>0) if last else b,bool(a>0) if a else b)
def main(root):
 global PINS
 coverage=json.loads((root.parent/"coverage.json").read_text())
 assert len(coverage["months"])==12 and all(m.startswith("2020-") and "sha256" in info for m,info in coverage["months"].items())
 PINS={m:v["sha256"] for m,v in coverage["months"].items()}
 h,bad=read(root);p=daily(h);assert len(p)==coverage["complete_d1_days"]
 marks=make(p);keys=[v[0] for v in marks]
 rows=[];tie=0;skips=0
 for o in sorted(p):
  x=pred(p,marks,keys,o)
  if x is None or o+DAY not in p:skips+=1;continue
  if p[o]==p[o+DAY]:tie+=1;continue
  rows.append((o,p[o+DAY]>p[o],*x))
 assert len(rows)>=120
 o,y,em,lst,grammar=map(np.asarray,zip(*rows));m=o.astype("datetime64[ms]").astype("datetime64[M]")
 months=np.unique(m);tests=np.random.default_rng(20261211).integers(len(months),size=(2000,len(months)))
 def bal(a):
  if a[2]==0 or a[3]==0:return None
  return .5*(a[0]/a[2]+a[1]/a[3])
 def counts(a,z):return [int((a&z).sum()),int((~a&~z).sum()),int(z.sum()),int((~z).sum())]
 def matrix(a):return np.array([counts(a[m==k],y[m==k]) for k in months])
 ref=matrix(em);scores={}
 for name,v in {"ema50_200_d1":em,"persistence_d1":lst,"braid":grammar}.items():
  a=matrix(v);delta=[x-z for i in tests if (x:=bal(a[i].sum(0))) is not None and (z:=bal(ref[i].sum(0))) is not None]
  scores[name]=dict(ba=bal(a.sum(0)),delta_ci95=np.quantile(delta,[.025,.975]).tolist(),changes=int((v!=em).sum()),repairs=int(((v==y)&(em!=y)).sum()),new_errors=int(((v!=y)&(em==y)).sum()),
  months={str(k):{"n":int(a[j,2:].sum()),"ba":bal(a[j])} for j,k in enumerate(months)})
 for k in map(int,o):
  p0={a:b for a,b in p.items() if a<k}
  m0=make(p0);assert pred(p0,m0,[x[0] for x in m0],k)==pred(p,marks,keys,k)
 pers=matrix(lst);a=matrix(grammar)
 delta=[x-z for i in tests if (x:=bal(a[i].sum(0))) is not None and (z:=bal(pers[i].sum(0))) is not None]
 scores["braid"]["delta_persistence_ci95"]=np.quantile(delta,[.025,.975]).tolist()
 scores["braid"]["persistence_repairs"]=int(((grammar==y)&(lst!=y)).sum())
 scores["braid"]["persistence_new_errors"]=int(((grammar!=y)&(lst==y)).sum())
 assert len(daily({k:v for i,(k,v) in enumerate(sorted(h.items())) if i!=0}))==len(p)-1
 return dict(n=len(rows),ties=tie,input_days=len(p),dropped_for_hole_or_warmup=skips,quarantined_h1=bad,monthly_blocks=len(months),pins=PINS,scores=scores,no_fit=True)
if __name__=="__main__":print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))
