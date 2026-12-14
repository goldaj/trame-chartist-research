import csv,gzip,hashlib,json,sys
from pathlib import Path
from datetime import datetime
import numpy as np
R=Path(sys.argv[1]); H=3600; DAY=24*H; A=1483228800; E=1546300800; C=1514764800
P={2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e'}
P[2018]='5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822'
D={}
for y,h in P.items():
 f=R/'input'/f'BTCUSD_bitstamp_1min_{y}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 with gzip.open(f,'rt') as s:
  for row in csv.DictReader(s):
   a=int(datetime.fromisoformat(row['datetime_utc']).timestamp());assert A<=a<E and a%60==0
   k=a-a%H;n,o,z,g=D.get(k,(0,None,None,True))
   D[k]=(n+1,float(row['open']) if not n else o,float(row['close']),g and (a-k)//60==n)
B={j:int(z>o) if z!=o else -1 for j,(n,o,z,g) in D.items() if n==60 and g}
rows=[];order=[];neg=dict(gap=0,zero=0)
for o in range(A+13*H,E,H):
 J=range(o-13*H,o-H,H)
 if not all(j in B for j in J):neg['gap']+=1;continue
 x=np.array([B[j] for j in J])
 if np.any(x<0):neg['zero']+=1;continue
 assert len(x)==12 and J[-1]+H==o-H
 rows.append(x);order.append(o)
O=np.array(order);Z=np.array(rows)
V=Z.copy()
for i,o in enumerate(O):V[i,:6]=np.random.default_rng(int(o//H)+141103).permutation(V[i,:6])
def group(T,mask):
 G={}
 for w in T[mask]:
  a,b=w[:6],w[6:];f=(a!=b)
  key=(int(np.packbits(b)[0]),int(a.sum()),int(np.count_nonzero(a[1:]!=a[:-1])),int(f.sum()))
  peak=now=0
  for x in f:
   now=now+1 if x else 0;peak=max(peak,now)
  r,s,c=G.get(key,(7,0,0));G[key]=(min(r,peak),max(s,peak),c+1)
 return G
def stats(T,mask):
 g=group(T,mask);u=list(g.values()); recurring=sum(c>=2 for _,_,c in u); split=sum(r!=s for r,s,c in u)
 q1=group(T,mask&(O<C));q2=group(T,mask&(O>=C));Q=set(q1)&set(q2)
 return dict(n=int(mask.sum()),classes=len(u),repeated=recurring,split=split,split_mass=sum(c for r,s,c in u if r!=s),seen_both_years=len(Q),
             split_both_years=sum(q1[j][0]!=q1[j][1] and q2[j][0]!=q2[j][1] for j in Q))
out=dict(pins=P,rejected=neg,metrics={})
for name,base in [('h',np.ones(len(O),bool)),('j',O%DAY==0)]:
 out['metrics'][name]={p:{k:stats(q,base&m) for k,q in [('actual',Z),('permuted',V)]} for p,m in [('all',np.ones(len(O),bool)),('2017',O<C),('2018',O>=C)]}
print(json.dumps(out))
