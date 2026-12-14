"""Read pinned Bitstamp and frozen CUT, no 2022 data."""
import csv, gzip, hashlib, sys, json, math, itertools
from datetime import datetime
import numpy as np
from pathlib import Path
src,ref=map(Path,sys.argv[1:])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"
assert hashlib.sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
a,b=1609459200,1640995200
z=np.load(ref); t=z["t"]; assert (t<b).all() and (t%3600==0).all()
y=z["y"]; cut=z["cut"]>z["prior"]
def ba(pred,labels):
    return float(sum(np.mean(pred[labels==v]==v) for v in (False,True))/2)
hours={}
with gzip.open(src,"rt") as f:
    for row in csv.DictReader(f):
        tt=int(datetime.fromisoformat(row["datetime_utc"]).timestamp())
        assert a<=tt<b and tt%60==0
        if tt+60<b:hours.setdefault(tt//3600,[]).append((tt%3600,float(row["open"]),float(row["close"]),float(row["volume"])))
def parse(x,ord,mode):
    base=[0,0];ctx=[[0,0] for _ in range(2**ord)];start=0;h=0;top=bot=1
    out=[]
    for i,v in enumerate(x):
       known=i-start>=ord;c=ctx[h] if known and mode!='uniform' else [0,0]
       if mode!='fixed' and (mode!='credit' or sum(c)>0):
           top*=(2*c[v]+1)*(2*sum(base)+2)
           bot*=(2*base[v]+1)*(2*sum(c)+2)
       if known and mode not in ('uniform','fixed'):ctx[h][v]+=1
       base[v]+=1;h=(2*h+v)%(2**ord)
       gain=top>=2*bot;cap=i-start==7
       if gain or cap:
          out.append((i+1,base[1]-base[0],gain and not cap))
          base=[0,0];ctx=[[0,0] for _ in range(2**ord)];start=i+1;h=0;top=bot=1
    return out
assert parse([0,0,1],2,'raw')==[(3,-1,True)]
assert not parse([0,0,1],2,'credit')
spec=[(2,'credit'),(1,'credit'),(2,'raw'),(2,'uniform'),(2,'fixed')]
orig=np.where((t>=a)&(t<b))[0]
x=np.zeros((len(orig),6),int); valid=zero=0; events=np.zeros(5,int); eligible=np.zeros(5,int)
for j,i in enumerate(orig):
    q=hours.get(int(t[i])//3600-3,[])
    if [v[0] for v in q]!=list(range(0,3600,60)):continue
    valid+=1
    ar=np.asarray(q); s=np.sign(ar[4::5,2]-ar[::5,1]).astype(int)
    if np.any(s==0):zero+=1;continue
    word=(s>0).astype(int).tolist()
    P=[parse(word,*a) for a in spec]
    events+=np.asarray([len(g) for g in P])
    eligible+=np.asarray([bool(g and g[-1][1]) for g in P])
    if not P[0] or not P[0][-1][2] or P[0][-1][1]==0:continue
    x[j,:5]=[int(np.sign(g[-1][1])) if g else 0 for g in P]
    x[j,5]=int(np.sign(ar[-1,2]-ar[0,1]))
base=cut[orig];Y=y[orig];g0=float(ba(cut,y))
result=dict(n=len(orig),aligned=valid,zero=zero,emission_totals=events.tolist(),own_nonzero=eligible.tolist(),cut=ba(base,Y),global_cut=g0,arms={})
for j,k in enumerate(('credit2','credit1','raw2','uniform','fixed','net')):
    use=x[:,j]!=0;p=np.where(use,x[:,j]>0,base)
    rp=(p==Y)&(base!=Y);dm=(p!=Y)&(base==Y)
    G=cut.copy();G[orig]=p
    O=cut.copy();O[orig[rp]]=Y[rp]
    result['arms'][k]=dict(n=int(use.sum()),rep=int(rp.sum()),harm=int(dm.sum()),ba=ba(p,Y),glob=ba(G,y),ceiling=ba(O,y))
print(json.dumps(result))
