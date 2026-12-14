"""Pass frozen 2021 minute CSV and pre-2022 TWIN npz."""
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
orig=np.where((t-172800>=a)&(t<b))[0]
cohort=[]
for i in orig:
    start=int(t[i])-172800
    if not all(j in minutes for j in range(start,start+23*3600+1,60)):continue
    p=np.asarray([minutes[j] for j in range(start,start+23*3600+1,3600)])
    u,v=np.diff(p[:12]),np.diff(p[12:])
    v1,v2=u@u,v@v
    s1,s2=np.sign(u.sum()),np.sign(v.sum())
    on=(s1*s2==-1 and v1!=v2)
    q=s1 if v1<v2 else s2
    cohort.append((i,on,q,-q,s1,np.sign(p[-1]-p[0])))
ids=np.asarray([o[0] for o in cohort],int)
x=np.asarray([o[1:] for o in cohort])
Y=y[ids]; base=twin[ids]
out=dict(n=len(ids),missing=int(len(orig)-len(ids)),activation=int(x[:,0].sum()),base=ba(base,Y),global_base=ba(twin,y),arms={})
for j,k in enumerate(("quiet","volatile","early","net"),1):
    use=(x[:,0]!=0)&(x[:,j]!=0)
    pred=np.where(use,x[:,j]>0,base)
    repair=(pred==Y)&(base!=Y);harm=(pred!=Y)&(base==Y)
    G=twin.copy();G[ids]=pred
    O=twin.copy();O[ids[repair]]=Y[repair]
    out["arms"][k]=dict(ba=ba(pred,Y),rep=int(repair.sum()),harm=int(harm.sum()),global_ba=ba(G,y),ceiling=ba(O,y))
print(json.dumps(out))
