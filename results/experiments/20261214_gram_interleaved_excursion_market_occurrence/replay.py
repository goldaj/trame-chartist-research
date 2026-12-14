import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
import numpy as np
pins={}
def read(roots,slug,expected,extra=None):
 out={};files=sorted(f for root in roots for f in Path(root).glob(f'{slug}-1h-202[01]-??.zip'))
 if extra:files.append(Path(extra))
 assert len(files)==expected
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in pins
  pins[n]=h
  with zipfile.ZipFile(f) as z:
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1577836800000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    assert k//1000 not in out
    out[k//1000]=float(np.log(float(row[4])/float(row[1])))
 return out
from collections import Counter
import datetime
btc=read(sys.argv[1:2],'BTCUSDT',24);eth=read(sys.argv[2:4],'ETHUSDT',24,sys.argv[4])
class Parse:
 def __init__(self):self.open=[None,None];self.x=[0,0];self.w=[set(),set()];self.wrap=Counter();self.durations=[[],[]];self.censored=[0,0]
 def reset(self):
  for j in [0,1]:
   self.censored[j]+=self.open[j] is not None
   self.open[j]=None;self.x[j]=0
 def tick(self,t,sub,q):
  starts=self.open.copy()
  new=[u+v for u,v in zip(self.x,q)]
  for j in [0,1]:
   if q[j] and not self.x[j]:
    self.open[j]=(t,sub)
  for j in [0,1]:
   k=1-j
   if self.x[j] and not new[j]:
    assert self.open[j] is not None
    self.durations[j].append((t-self.open[j][0])//3600)
    if starts[k] is not None and starts[k]<self.open[j] and new[k]:
     self.wrap[j]+=1;self.w[j].add(t)
    self.open[j]=None
  self.x=new
 def result(self):
  return dict(closures=[len(k) for k in self.durations],wrapped=[self.wrap[j] for j in [0,1]],censored=self.censored,
   duration_h_median=[float(np.median(k)) for k in self.durations],wrapped_days=len({t//86400 for t in self.w[0]|self.w[1]}))
out={}
for year,lo,hi in [(2020,1577836800,1609459200),(2021,1609459200,1640995200)]:
 t=[t for t in sorted(btc.keys()&eth.keys()) if lo<=t<hi]
 p={k:Parse() for k in ['sync','btc_first','eth_first']}
 n=0
 for i,o in enumerate(t):
  if i and o!=t[i-1]+3600:
   n+=1
   for m in p.values():m.reset()
  a=int(np.sign(btc[o]));b=int(np.sign(eth[o]))
  p['sync'].tick(o,0,[a,b])
  p['btc_first'].tick(o,0,[a,0]);p['btc_first'].tick(o,1,[0,b])
  p['eth_first'].tick(o,0,[0,b]);p['eth_first'].tick(o,1,[a,0])
 for m in p.values():m.reset()
 assert len({tuple(m.result()['closures']) for m in p.values()})==1
 out[year]=dict(hours=len(t),gaps=n,arms={k:m.result() for k,m in p.items()},differences={k:[len(m.w[j]^p['sync'].w[j]) for j in [0,1]] for k,m in p.items() if k!='sync'})
print(json.dumps(dict(years=out,pins=pins)))
