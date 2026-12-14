"""Run daily sign-ladder pilot with frozen 2021 BTC and TWIN."""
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
def snap(v):
    assert len(v)==5
    return v[0] if v[0]!=0 and v[0]==v[1] and np.all(v[2:]==-v[0]) else 0
assert snap(np.array([1,1,-1,-1,-1]))==1 and snap(np.array([1,0,-1,-1,-1]))==0
orig=np.where((t-172800>=a)&(t<b))[0]
cohort=[]
for i in orig:
    end=int(t[i])-86400-3600
    if not all(j in minutes for j in range(end-16*3600,end+1,60)):continue
    ix=np.array([0,1,2,4,8,16])
    p=np.asarray([minutes[end-3600*j] for j in ix])
    a1=np.sign(p[0]-p[1:]); a2=np.sign(-np.diff(p))
    m=snap(a1); d=snap(a2)
    loose=a1[0] if a1[0]!=0 and np.all(a1[2:]==-a1[0]) else 0
    cohort.append((i,m,d,loose,a1[-1] if m else 0))
ids=np.asarray([o[0] for o in cohort],int)
x=np.asarray([o[1:] for o in cohort])
Y=y[ids];base=twin[ids]
out=dict(n=len(ids),missing=int(len(orig)-len(ids)),intersection=int(((x[:,0]!=0)&(x[:,1]!=0)).sum()),base=ba(base,Y),global_base=ba(twin,y),arms={})
for j,k in enumerate(("nested","disjoint","loose","net_on_mask")):
    use=x[:,j]!=0;p=np.where(use,x[:,j]>0,base)
    rp=(p==Y)&(base!=Y);dm=(p!=Y)&(base==Y)
    G=twin.copy();G[ids]=p;C=twin.copy();C[ids[rp]]=Y[rp]
    out["arms"][k]=dict(ba=ba(p,Y),activ=int(use.sum()),rep=int(rp.sum()),harm=int(dm.sum()),glob=ba(G,y),ceiling=ba(C,y))
print(json.dumps(out))
