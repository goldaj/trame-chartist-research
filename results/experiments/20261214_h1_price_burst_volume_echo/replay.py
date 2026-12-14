"""Pass frozen 2021 minute CSV and pre-2022 CUT npz."""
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
orig=np.where((t>=a)&(t<b))[0]
x=np.zeros((len(orig),4),int); valid=equal=0
for j,i in enumerate(orig):
    q=hours.get(int(t[i])//3600-3,[])
    if [v[0] for v in q]!=list(range(0,3600,60)):continue
    valid+=1
    w=np.asarray(q);r=np.log(w[:,2]/w[:,1]);v=w[:,3]
    im=np.argmax(abs(r));vm=np.argmax(v)
    if r[im]==0 or sum(abs(r)==abs(r[im]))!=1 or sum(v==v[vm])!=1:equal+=1;continue
    sign=int(np.sign(r[im]))
    if 1<=vm-im<=3:x[j,0]=sign;x[j,3]=int(np.sign(w[-1,2]-w[0,1]))
    if 1<=im-vm<=3:x[j,1]=sign
    if 1<=(vm+30)%60-im<=3:x[j,2]=sign
base=cut[orig];Y=y[orig]
out=dict(n=len(orig),valid=valid,equal=equal,cut=ba(base,Y),global_cut=ba(cut,y),arms={})
for j,k in enumerate(("echo","lead","shift","net")):
    use=x[:,j]!=0
    p=np.where(use,x[:,j]>0,base)
    rp=(p==Y)&(base!=Y);dm=(p!=Y)&(base==Y)
    G=cut.copy();G[orig]=p
    O=cut.copy();O[orig[rp]]=Y[rp]
    out["arms"][k]=dict(ba=ba(p,Y),activ=int(use.sum()),rep=int(rp.sum()),harm=int(dm.sum()),glob=ba(G,y),ceiling=ba(O,y))
print(json.dumps(out))
