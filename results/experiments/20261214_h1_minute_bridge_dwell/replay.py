"""Research only. Pass frozen 2021 minute CSV and pre-2022 CUT npz."""
import csv, gzip, hashlib, sys, json, math, itertools
from datetime import datetime
import numpy as np
from pathlib import Path
src,ref=map(Path,sys.argv[1:])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"
assert hashlib.sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
a,b=1609459200,1640995200
z=np.load(ref); t=z["t"]; assert (t<b).all()
y=z["y"]; cut=z["cut"]>z["prior"]
def sgn(v): return int(v>1e-10)-int(v< -1e-10)
def ba(pred, labels):
    return float(sum(np.mean(pred[labels==v]==v) for v in (False,True))/2)
hours={}
with gzip.open(src,"rt") as f:
    for row in csv.DictReader(f):
        tt=int(datetime.fromisoformat(row["datetime_utc"]).timestamp())
        assert a<=tt<b and tt%60==0
        if tt+60<b: hours.setdefault(tt//3600,[]).append((tt%3600,math.log(float(row["close"]))))
cohort=(t>=a)&(t<b); orig=np.where(cohort)[0]; yy=y[cohort]; base=cut[cohort]
votes=np.zeros((len(orig),4),int); valid=np.zeros(len(orig),bool)
for j,i in enumerate(orig):
    h=int(t[i])//3600-3 # hour close E; origin E+3600; target E+7200
    q=hours.get(h,[])
    if [x[0] for x in q]!=list(range(0,3600,60)): continue
    valid[j]=True
    p=np.array([v for _,v in q]); r=p-np.linspace(p[0],p[-1],60)
    seq=[sgn(float(v)) for v in r[1:-1]]
    lens={-1:0,1:0}
    for v,it in itertools.groupby(seq):
       n=len(list(it))
       if v:lens[v]=max(lens[v],n)
    votes[j]=sgn(lens[1]-lens[-1]),sgn(sum(seq)),sgn(float(sum(r))),sgn(float(p[-1]-p[0]))
mask=votes[:,0]!=0
out=dict(n=int(len(yy)),valid=int(valid.sum()),emissions=int(mask.sum()),cut=ba(base,yy),global_cut=ba(cut,y),arms={})
for j,k in enumerate(("dwell","count","mass","slope")):
    use=mask&(votes[:,j]!=0)
    pred=np.where(use,votes[:,j]>0,base)
    repair=(pred==yy)&(base!=yy); harm=(pred!=yy)&(base==yy)
    oracle=cut.copy();oracle[orig[repair]]=y[orig[repair]]
    out["arms"][k]=dict(ba=ba(pred,yy),rep=int(repair.sum()),harm=int(harm.sum()),global_ceiling=ba(oracle,y),effective=int(use.sum()))
print(json.dumps(out))
