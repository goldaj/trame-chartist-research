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
def local(w, b=0):
 for row in w:
  for i,r in enumerate(row):
   if r>=.001:b=b & ~(3<<(2*i)) | (1<<(2*i))
   elif r<=-.001:b=b & ~(3<<(2*i)) | (2<<(2*i))
 return b
def flat(w, x=0):
 for row in w:
  u=max(row)>=.001;d=min(row)<=-.001
  if u or d:
   x=int(u and not d)+2*int(d and not u)
 return x
def token(b):return int(bool(b&5))+2*int(bool(b&10))
G={}
for k in (1,2,4,8,16,24):
 r=dict(full_identified=0,local_token_identified=0,local_token_replayed=0,flat_identified=0,flat_token_replayed=0)
 for w in W:
  suff=w[-k:]
  local_states={local(suff,b) for b in range(16)}
  assert (len(local_states)==1)==all(any(abs(row[i])>=.001 for row in suff) for i in range(2))
  flat_states={flat(suff,b) for b in range(4)}
  assert (len(flat_states)==1)==any(abs(x)>=.001 for row in suff for x in row)
  r['full_identified']+=len(local_states)==1
  r['local_token_identified']+=len({token(b) for b in local_states})==1
  r['local_token_replayed']+=token(local(w))==token(local(suff))
  r['flat_identified']+=len(flat_states)==1
  r['flat_token_replayed']+=flat(w)==flat(suff)
 G[k]=r
print(json.dumps(dict(n=len(W),suffix=G)))
