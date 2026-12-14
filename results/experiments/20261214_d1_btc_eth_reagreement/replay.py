"""Use official hourly Binance archives + adjacent CHECKSUM and frozen TWIN."""
import csv, hashlib, io, json, math, sys, zipfile
from pathlib import Path
import numpy as np
x1,x2,ref=map(Path,sys.argv[1:])
a,b=1609459200,1640995200
assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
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
B,bmeta=read(x1,"BTCUSDT");E,emeta=read(x2,"ETHUSDT")
r=np.load(ref); t=r["t"];assert (t<b).all() and (t%86400==0).all()
y=r["y"];fbase=r["additive"]>r["prior"]; ix=[]; vv=[]; missing=0
for i,tt in enumerate(t):
    day=int(tt)-172800
    if not a<=day<b:continue
    marks=range(day,day+23*3600,3600)
    if not all(k in B and k in E for k in marks):missing+=1;continue
    bp=np.asarray([B[k] for k in marks]);ep=np.asarray([E[k] for k in marks])
    bs=np.sign(bp[:,1]-bp[:,0]);es=np.sign(ep[:,1]-ep[:,0])
    c=bs[-1];n=0
    if c!=0:
       for j in reversed(range(len(bs))):
          if bs[j]!=c or es[j]!=c:break
          n+=1
    on=2<=n<=6 and bs[-n-1]*es[-n-1]==-1
    ix.append(i);vv.append((c if on else 0,bs[-n-1] if on else 0,np.sign(bp[-1,1]-bp[0,0]) if on else 0))
ix=np.asarray(ix,int);vv=np.asarray(vv); Y=y[ix]; base=fbase[ix]
def ba(p,q):return float((np.mean(p[q]==True)+np.mean(p[~q]==False))/2)
res=dict(n=len(ix),missing=missing,twin=ba(base,Y),global_twin=ba(fbase,y),arms={},sources=[bmeta,emeta])
for j,k in enumerate(("agreement","prior","net")):
    use=vv[:,j]!=0;p=np.where(use,vv[:,j]>0,base)
    rp=(p==Y)&(base!=Y);dm=(p!=Y)&(base==Y)
    G=fbase.copy();G[ix]=p;C=fbase.copy();C[ix[rp]]=Y[rp]
    res["arms"][k]=dict(ba=ba(p,Y),activ=int(use.sum()),rep=int(rp.sum()),harm=int(dm.sum()),glob=ba(G,y),ceiling=ba(C,y))
print(json.dumps(res))
