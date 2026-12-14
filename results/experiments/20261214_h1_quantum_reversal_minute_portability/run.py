from pathlib import Path
from decimal import Decimal
from collections import defaultdict,Counter
from statistics import median
import datetime as dt, json,hashlib,sys
def sign(x):return (x>0)-(x<0)
def path(G,q,idx):
 C=[Decimal(0),Decimal(0)];t=[[],[]]
 for k,z in sorted(G.items()):
   for side in range(2):
    C[side]+=z[side+idx]
    while len(t[side])<20 and C[side]>=(len(t[side])+1)*q:t[side].append(k)
 pairs=[(max(x,y),min(x,y),sign(y-x)) for x,y in zip(*t)]
 old=last=0;event=None
 for P in pairs:
    new=P[-1]
    if new*old<0 and event is None:event=P
    if new:old=new;last=new
 return pairs,event,last

import zipfile,csv,io
def build_net(z,t):
 return sum(a[0]-a[1] for l,a in z.items() if l<=t)
def check(G,coarse,q,C):
 pairs,e,last=path(G,q,0)
 H=defaultdict(lambda:[Decimal(0)]*2)
 for t,z in G.items():
  g=H[(t//60000+1)*60000]
  g[0]+=z[0];g[1]+=z[1]
 ps,h,ls=path(H if coarse else G,q,0)
 C['windows']+=1; C['ranks']=C.get('ranks',0)+len(ps);C['indeterminate_minute']+=sum(z[-1]==0 for z in ps)
 C['emissions']+=h is not None
 if h:C['opposite_net']+=sign(build_net(H if coarse else G,h[0]))==-h[-1]
 if coarse:
  C['actual_ms_emissions']+=e is not None
  C['lost']+=e is not None and h is None
  C['new']+=h is not None and e is None
  if e and h:
   C['common']+=1;C['opposite']+=e[-1]!=h[-1]
out=defaultdict(Counter)
with zipfile.ZipFile(sys.argv[1]) as z:
 raw=z.read('manifest.json');assert hashlib.sha256(raw).hexdigest()=="d8ac2a36b8461eb13fba2f866130d93af9b32f2e4007e9a24327e2e6f8bd3e3f"
 m=json.loads(raw);assert len(m)==402
 for name in z.namelist():
  if not name.startswith('windows/'):continue
  key=Path(name).stem;body=z.read(name)
  assert m[key]['valid'] and hashlib.sha256(body).hexdigest()==m[key]['sha256']
  assert key[:4] in ('2019','2020','2021')
  G=defaultdict(lambda:[Decimal(0)]*2)
  for _,t,v,_ in json.loads(body,parse_float=Decimal):G[t][int(v<0)]+=abs(v)
  for q in (Decimal('.1'),Decimal(1),Decimal(10)):check(G,True,q,out[f'bitfinex:{q}'])
assert out['bitfinex:0.1']['windows']==300
p=Path(sys.argv[2]);assert hashlib.sha256(p.read_bytes()).hexdigest()=="cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2"
lo=int(dt.datetime(2021,11,1,tzinfo=dt.timezone.utc).timestamp()*1000); hi=lo+30*86400000
D={}
with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(p.stem+'.csv')) as f:
 for r in csv.reader(f):
  t=int(r[0]);assert lo<=t<hi and t%60000==0 and t not in D
  if int(r[6])!=t+59999:continue
  tot,b=Decimal(r[5]),Decimal(r[9]);assert 0<=b<=tot
  D[t]=[b,tot-b]
for t in range(lo+3600000,hi+1,3600000):
 a=list(range(t-17*60000,t-5*60000,60000))
 if any(k not in D for k in a):continue
 G={k+60000:D[k] for k in a}
 for q in (Decimal('.1'),Decimal(1),Decimal(10)):check(G,False,q,out[f'binance:{q}'])
print(json.dumps({k:dict(v) for k,v in out.items()},indent=2))
