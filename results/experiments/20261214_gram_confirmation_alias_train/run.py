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
def first(w,d,local,mode):
 a=0
 for i,r in enumerate(w[:-1],1):
  x,y=(d*s for s in r)
  hi=x>=.001 or y>=.001
  if local:
   for j,v in ((1,x),(2,y)):
    if v>=.001:a|=j
    if v<=-.001:a&=~j
  else:
   if hi:a=1
   if x<=-.001 or y<=-.001:a=0
  if a and min(x,y)>0 and (mode=='all' or mode=='strong' and hi or mode=='weak' and not hi):
   return i+1,hi
 return 0,False
out=dict(n=len(W),results={})
for d,name in [(1,'up'),(-1,'down')]:
 out['results'][name]={}
 for mode in ['all','strong','weak']:
  F=[first(w,d,False,mode) for w in W];L=[first(w,d,True,mode) for w in W]
  f=[v[0] for v in F];l=[v[0] for v in L]; fyes=[i for i in f if i];lyes=[i for i in l if i]
  n=sum(a!=b for a,b in zip(f,l))
  if mode=='strong':assert n==0
  out['results'][name][mode]=dict(flat=len(fyes),local=len(lyes),rank_different=n,median_flat=median(fyes),median_local=median(lyes),first_flat_strong=sum(s for _,s in F),first_local_strong=sum(s for _,s in L))
print(json.dumps(out))
