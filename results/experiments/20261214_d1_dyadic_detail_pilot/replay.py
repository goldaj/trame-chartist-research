"""Run dyadic D1 pilot with 2021 minute input and frozen TWIN."""
import csv, gzip, hashlib, sys, json, math, itertools
from datetime import datetime
import numpy as np
from pathlib import Path
src,ref=map(Path,sys.argv[1:])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"
assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
a,b=1609459200,1640995200
z=np.load(ref); t=z["t"]; assert (t<b).all() and (t%86400==0).all()
y=z["y"]; twin=z["additive"]>z["prior"]
def ba(pred,labels):
    return float(sum(np.mean(pred[labels==v]==v) for v in (False,True))/2)
minutes={}
with gzip.open(src,"rt") as f:
    for row in csv.DictReader(f):
        tt=int(datetime.fromisoformat(row["datetime_utc"]).timestamp())+60
        assert a<tt<=b and tt%60==0 and tt not in minutes
        if tt<b:minutes[tt]=math.log(float(row["close"]))
def parse(d,how):
    s=cl=0;j=0;e=[];values=[]
    for i,x in enumerate(d,1):
        s+=x
        cl+=x if how=='detail' else 2*(x!=0) if how=='cadence' else 0
        j+=1
        if abs(cl)>=4 or j==3:
            e.append(i);values.append(s);s=cl=j=0
    return tuple(e),int(np.sign(values[-1])) if values else 0
assert parse([2,2,0,0,0,0],"detail")==((2,5),0)
orig=np.where((t-172800>=a)&(t<b))[0]
cohort=[]
for i in orig:
    start=int(t[i])-172800
    if not all(j in minutes for j in range(start,start+23*3600+1,60)):continue
    cohort.append((i,np.asarray([minutes[j] for j in range(start,start+23*3600+1,3600)])))
ids=np.asarray([i for i,p in cohort],int);Y=y[ids];base=twin[ids]
out=dict(n=len(ids),missing=int(len(orig)-len(ids)),base=ba(base,Y),global_base=ba(twin,y),phases={})
for phase in (0,1):
    rows=[];edges=[]
    for i,p in cohort:
       pp=p[phase:phase+23]; signs=np.sign(np.diff(pp)).astype(int)
       d=signs[1::2]-signs[::2]
       g=[parse(d,h) for h in ('detail','cadence','fixed')]
       edges.append([g[0][0]!=g[q][0] for q in (1,2)])
       rows.append([q[1] for q in g]+[int(np.sign(d.sum())),int(np.sign(pp[-1]-pp[0]))])
    x=np.asarray(rows);m=x[:,0]!=0
    phaseout=dict(activated=int(m.sum()),boundaries=np.sum(edges,axis=0).tolist(),arms={})
    for j,k in enumerate(('detail','cadence','fixed','sum','return')):
       use=m&(x[:,j]!=0)
       p=np.where(use,x[:,j]>0,base)
       rp=(p==Y)&(base!=Y);dm=(p!=Y)&(base==Y)
       G=twin.copy();G[ids]=p
       O=twin.copy();O[ids[rp]]=Y[rp]
       phaseout['arms'][k]=dict(ba=ba(p,Y),rep=int(rp.sum()),harm=int(dm.sum()),glob=ba(G,y),ceiling=ba(O,y))
    out['phases'][phase]=phaseout
print(json.dumps(out))
