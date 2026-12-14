import csv,gzip,hashlib,io,json,math,sys,zipfile
from datetime import datetime
from pathlib import Path
from statistics import median
R=Path(sys.argv[1]); A=1577836800; C=1609459200; H=3600; DAY=24*H
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
f=R/'input/BTCUSD_bitstamp_1min_2020.csv.gz'
assert sha(f)=='cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532'
B={};U={}
with gzip.open(f,'rt') as s:
 for r in csv.DictReader(s):
  t=int(datetime.fromisoformat(r['datetime_utc']).timestamp());assert A<=t<C and t%60==0
  b=t-t%H;n,o,z,g=B.get(b,(0,None,None,True))
  B[b]=(n+1,float(r['open']) if n==0 else o,float(r['close']),g and (t-b)//60==n)
B={b:math.log(z/o) for b,(n,o,z,g) in B.items() if n==60 and g}
paths=sorted((R/'exotic798/source').glob('ETHUSDT-1h-2020-??.zip'));assert len(paths)==12
for f in paths:
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and sha(f)==h
 with zipfile.ZipFile(f) as q:
  for r in csv.reader(io.TextIOWrapper(q.open(q.namelist()[0]))):
   if r[0]=='open_time':continue
   t,c=int(r[0]),int(r[6]); assert A*1000<=t<C*1000
   if t%(H*1000) or c-t!=H*1000-1:continue
   t//=1000;assert t not in U;U[t]=math.log(float(r[4])/float(r[1]))
W=[]
for o in range(A,C-DAY,DAY):
 k=list(range(o-25*H,o-H,H));assert len(k)==24 and k[-1]+H==o-H and o+DAY<C
 if all(j in B and j in U for j in k):W.append([(B[j],U[j]) for j in k])
def state(w,d):
 a=0;b=False
 for x,y in w:
  q=(d*x,d*y)
  for j,u in enumerate(q):
   if u>=.001:a|=1<<j
   elif u<=-.001:a&=~(1<<j)
  if min(q)<=-.001:b=False
  elif max(q)>=.001:b=True
 return int(bool(a)),int(b)
out=dict(n=len(W),by={})
for d,name in [(1,'up'),(-1,'down')]:
 result=dict(local=[],flat=[],terminal=[],rev_local=[],rev_flat=[])
 for w in W:
  a,b=state(w,d); ar,br=state(w[:-1][::-1]+w[-1:],d)
  assert (a,b)==state([x[::-1] for x in w],d)
  assert (a,b)==state((w+[(-.1,.1)])[:len(w)],d)
  assert not b or a
  result['local'].append(a);result['flat'].append(b)
  result['rev_local'].append(ar);result['rev_flat'].append(br)
  result['terminal'].append(int(max(d*s for s in w[-1])>=.001))
 L=result['local']; F=result['flat']; T=result['terminal']; R=result['rev_local']
 diff=[(a,b,c,h) for a,b,c,h in zip(L,F,T,R) if a!=b]
 out['by'][name]=dict(on={k:sum(v) for k,v in result.items()},
  local_vs_flat=len(diff),local_diff_without_terminal=sum(c==0 for a,b,c,h in diff),
  local_diff_survives_reversed=sum(a==h for a,b,c,h in diff),
  rev_local_vs_rev_flat=sum(a!=b for a,b in zip(R,result['rev_flat'])),
  local_vs_reversed=sum(a!=h for a,h in zip(L,R)),flat_vs_reversed=sum(a!=h for a,h in zip(F,result['rev_flat'])))
print(json.dumps(out))
