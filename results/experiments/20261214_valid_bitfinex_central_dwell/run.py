from pathlib import Path
from statistics import median
from decimal import Decimal
from collections import Counter,defaultdict
import hashlib,datetime as dt,json,sys
def bounds(W,strict):
 S={(0,0,False)};closed=(9,0,False)
 def step(s,x):
  a,r,q=s
  if s==closed:return s
  if x==0:return (a,1,q or r==1) if a else s
  if a==0:return (x,0,False)
  if x==a:return (a,0 if strict else r,q)
  return closed if q else (x,0,False)
 p=b=99
 for j,m in enumerate(W,1):
  S={step(s,x) for s in S for x in m}
  if p==99 and closed in S:p=j
  if b==99 and S=={closed}:b=j
 return p,b
path=Path(sys.argv[1]);raw=(path/'manifest.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=="05f35658a9b5e77d65f235c439135b707a46dd7f805403d36e69b34822545bf2"
m=json.loads(raw);assert len(m)==381
out=defaultdict(Counter)
for k,meta in m.items():
 f=path/(k+'.json')
 if not f.exists():continue
 body=f.read_bytes();assert meta['valid'] and hashlib.sha256(body).hexdigest()==meta['sha256']
 o=dt.datetime.strptime(k,'%Y%m%dT%H').replace(tzinfo=dt.timezone.utc)
 assert o.year in (2019,2020,2021)
 start=int(o.timestamp()*1000)-17*60000
 D=defaultdict(list)
 for _,t,_,p in json.loads(body,parse_float=Decimal):
  assert start<=t<start+720000
  D[(t-start)//60000].append((t,Decimal(p)))
 for bp in (5,10):
  c=out[f'{o.year}:{bp}'];c['raw']+=1
  if not D[0]:c['anchor_missing']+=1;continue
  a=median(p for _,p in D[0])
  def stamp(p):
   return -1 if p*10000<a*(10000-bp) else 1 if p*10000>a*(10000+bp) else 0
  W=[]
  for j in range(1,12):
   v=D[j]
   last=max((t for t,_ in v),default=-1)
   W.append({stamp(p) for t,p in v if t==last} or {-1,0,1})
  d=bounds(W,True);h=bounds(W,False)
  assert all(q<=p for p,q in zip(d,h))
  c['eligible']+=1
  for s,(possible,certain) in [('strict',d),('witness',h)]:
   c[s+'_possible']+=possible<99;c[s+'_certain']+=certain<99;c[s+'_ambiguous']+=possible!=certain
  c['witness_only_certain']+=h[1]<99==d[1]
  c['witness_earlier_both_certain']+=h[1]<d[1]<99
  c['ambiguous_letter_windows']+=any(len(s)>1 for s in W)
assert sum(v['raw'] for k,v in out.items() if k.endswith(':5'))==279
print(json.dumps(out,indent=2))
