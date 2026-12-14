"""Use official hourly Binance archives + adjacent CHECKSUM and frozen TWIN."""
import csv, hashlib, io, json, math, sys, zipfile
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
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
y=r["y"];fbase=r["additive"]>r["prior"]
cut=int(np.datetime64('2021-07-01','s').astype(int))
start_eval=int(np.datetime64('2021-08-01','s').astype(int))
def feat(D,o):
    times=range(o-86400,o-3600,3600)
    if not all(j in D for j in times):return None
    ret=np.array([math.log(D[j][1]/D[j][0]) for j in times])
    out=[]
    for z in np.split(ret,[7,15]):
       sd=math.sqrt(z@z)
       out.extend([z.sum()/sd if sd else 0,np.mean(z>0)])
    return out
def label(D,o,ta):
    assert ta-o==86400 and ta<b
    if not all(j in D for j in (o-3600,ta-3600)):return None
    return D[ta-3600][1]>D[o-3600][1]
X=[];Z=[];yb=[];ye=[];yt=[];V=[];ix=[];dropped=[0,0]
for i,tt in enumerate(t):
    ta=int(tt);o=ta-86400
    if a<o and ta<cut:
       xb=feat(B,o); xe=feat(E,o); lb=label(B,o,ta);le=label(E,o,ta)
       if any(v is None for v in (xb,xe,lb,le)):
          dropped[0]+=1;continue
       X.append(xb);Z.append(xe);yb.append(lb);ye.append(le);yt.append(y[i])
    elif o>=start_eval:
       xb=feat(B,o)
       if xb is None:dropped[1]+=1;continue
       V.append(xb);ix.append(i)
scaler=StandardScaler().fit(X)
A,F,C=(scaler.transform(v) for v in (X,Z,V))
ix=np.asarray(ix,int); Y=y[ix]; base=fbase[ix]
def ba(p,q):return float((np.mean(p[q]==True)+np.mean(p[~q]==False))/2)
out=dict(train=len(X),n=len(ix),dropped=dropped,twin=ba(base,Y),same_train_label=int(np.sum(np.asarray(yb)==np.asarray(yt))),arms={},sources=[bmeta,emeta])
for name,U,z,wt in (
   ('BTC',A,yb,1),('ETH',F,ye,1),('pool',np.vstack([A,F]),np.r_[yb,ye],.5),
   ('shift_pool',np.vstack([A,F]),np.r_[yb,np.roll(ye,7)],.5)):
    m=LogisticRegression(C=1,tol=1e-8,max_iter=500).fit(U,z,sample_weight=np.full(len(z),wt))
    p=m.predict_proba(C)[:,1]; call=p>.5
    rp=(call==Y)&(base!=Y);dm=(call!=Y)&(base==Y)
    G=fbase.copy();G[ix]=call
    out['arms'][name]=dict(ba=ba(call,Y),brier=float(np.mean((p-Y)**2)),rep=int(rp.sum()),harm=int(dm.sum()),glob=ba(G,y))
print(json.dumps(out))
