"""Pass frozen 2021 minute CSV and pre-2022 CUT npz."""
import csv,gzip,hashlib,sys,json,math,io,zipfile
from datetime import datetime
import numpy as np
from pathlib import Path
src,ref,bpath,spath=map(Path,sys.argv[1:])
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
def read(path,symbol):
    out={}; bad=0; raw=0; files=[]
    for f in sorted(path.glob(symbol+"-1h-2021-??.zip")):
       h,name=Path(str(f)+".CHECKSUM").read_text().split()
       assert f.name==name and hashlib.sha256(f.read_bytes()).hexdigest()==h
       files.append((f.name,h))
       with zipfile.ZipFile(f) as z:
          assert len(z.namelist())==1
          reader=csv.reader(io.TextIOWrapper(z.open(z.namelist()[0])))
          for row in reader:
             if row[0]=="open_time":continue
             raw+=1
             t=int(row[0]); end=int(row[6])
             if t%3600000 or end!=t+3599999 or not a*1000<=t<b*1000:
                 bad+=1; continue
             k=t//1000
             assert k not in out
             out[k]=(float(row[1]),float(row[4]))
    assert len(files) in (11,12)
    return out,dict(bad=bad,rows=raw,files=files)
B,bmeta=read(bpath,"BTCUSDT");U,umeta=read(spath,"USDCUSDT")
ix=np.where((t>=a)&(t<b))[0];Y=y[ix];Q=cut[ix];V=np.zeros((len(ix),5));n=0
for j,i in enumerate(ix):
    k=int(t[i])-10800
    q=hours.get(k//3600,[])
    if k not in B or k not in U or [v[0] for v in q]!=list(range(0,3600,60)):continue
    n+=1
    bb=math.log(B[k][1]/B[k][0]); u=math.log(U[k][1]/U[k][0])
    ss=math.log(q[-1][2]/q[0][1]); uu=bb-u
    V[j]=np.sign([bb,uu,bb-ss,uu-ss,ss])
m1=V[:,0]*V[:,1]==-1;m2=V[:,2]*V[:,3]==-1
res=dict(n=len(ix),support=n,A=int(m1.sum()),B=int(m2.sum()),both=int((m1&m2).sum()),reference=ba(Q,Y),global_cut=ba(cut,y),arms={},sources=[bmeta,umeta],
         a_raw_disagrees_with_spot=int((m1&(V[:,0]*V[:,4]==-1)).sum()),
         a_adjusted_disagrees_with_spot=int((m1&(V[:,1]*V[:,4]==-1)).sum()))
for label,m,k in (("A_raw",m1,0),("A_adjusted",m1,1),("B_raw",m2,2),("B_adjusted",m2,3),("B_spot",m2,4)):
    use=m&(V[:,k]!=0);p=np.where(use,V[:,k]>0,Q)
    rp=(p==Y)&(Q!=Y);dm=(p!=Y)&(Q==Y)
    G=cut.copy();G[ix]=p;C=cut.copy();C[ix[rp]]=Y[rp]
    res["arms"][label]=dict(ba=ba(p,Y),activ=int(use.sum()),rep=int(rp.sum()),harm=int(dm.sum()),glob=ba(G,y),ceiling=ba(C,y))
print(json.dumps(res))
