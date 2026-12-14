"""Use official hourly Binance archives + adjacent CHECKSUM and frozen TWIN."""
import csv, hashlib, io, json, math, sys, zipfile
from pathlib import Path
import numpy as np
x1,x2,ref=map(Path,sys.argv[1:])
a,b=1598918400,1640995200
assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
def read(path,symbol):
    out={}; bad=0; raw=0; files=[]
    for f in sorted(path.glob(symbol+"-1h-20??-??.zip")):
       if not "2020-09"<=f.name[len(symbol)+4:-4]<="2021-12":continue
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
             out[k]=(float(row[1]),float(row[4]),float(row[5]))
    assert len(files)==16
    return out,dict(bad=bad,rows=raw,files=files)
B,bmeta=read(x1,"BTCUSDT");G,gmeta=read(x2,"PAXGUSDT")
r=np.load(ref); t=r["t"];assert (t<b).all() and (t%86400==0).all()
y=r["y"];fbase=r["additive"]>r["prior"]; ix=[]; vals=[]; missing=0; cached={}
def ctx(S,day):
    k=[S.get(j) for j in range(day,day+23*3600,3600)]
    if None in k:return None
    return math.log(k[-1][1]/k[0][0]),sum(v[2] for v in k)
for i,tt in enumerate(t):
    day=int(tt)-172800
    if day-7*86400<a:continue
    for d in range(8):
       k=day-d*86400
       if k not in cached:cached[k]=ctx(G,k)
    gx=[cached[day-d*86400] for d in range(8)]
    bx=ctx(B,day)
    if bx is None or any(v is None or v[1]<=0 for v in gx):missing+=1;continue
    gold,volume=gx[0]; btc=bx[0]
    sr=np.sign(btc-gold);sb=np.sign(btc)
    ix.append(i);vals.append((sr,sb,volume>np.median([v[1] for v in gx[1:]]),((day//86400+3)%7>=5)))
ix=np.asarray(ix,int);V=np.asarray(vals);Y=y[ix];Q=fbase[ix]
def ba(p,q):return float((np.mean(p[q]==True)+np.mean(p[~q]==False))/2)
res=dict(n=len(ix),missing=missing,twin=ba(Q,Y),global_twin=ba(fbase,y),arms={},sources=[bmeta,gmeta])
diff=V[:,0]*V[:,1]==-1
for title,m in (("all",np.ones(len(ix),bool)),("high_volume",V[:,2]>0),("low_volume",V[:,2]==0),("weekend",V[:,3]>0),("weekday",V[:,3]==0)):
    use=m&diff
    q=dict(support=int(m.sum()),disagreement=int(use.sum()))
    for j,k in enumerate(("gold","btc")):
       p=np.where(use,V[:,j]>0,Q)
       rp=(p==Y)&(Q!=Y);dm=(p!=Y)&(Q==Y)
       G=fbase.copy();G[ix]=p;C=fbase.copy();C[ix[rp]]=Y[rp]
       q[k]=dict(ba=ba(p,Y),rep=int(rp.sum()),harm=int(dm.sum()),glob=ba(G,y),ceiling=ba(C,y))
    res["arms"][title]=q
print(json.dumps(res))
