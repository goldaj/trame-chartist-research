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
cut=1625097600
start_eval=1627776000
A=[];C=[]; Y0=[];ix=[];dropped=[0,0]
def read_window(D,o):
    times=range(o-86400,o-3600,3600)
    if not all(j in D for j in times):return None
    return np.array([math.log(D[j][1]/D[j][0]) for j in times])
for i,tt in enumerate(t):
    ta=int(tt);o=ta-86400
    if not (a<o and ta<cut or o>=start_eval):continue
    x,v=read_window(B,o),read_window(E,o)
    g=int(o>=start_eval)
    if x is None or v is None:dropped[g]+=1;continue
    (C if g else A).append([x,v])
    if g:ix.append(i)
    else:Y0.append(y[i])
train=np.array(A); evals=np.array(C)
xt=train[:,0].reshape(-1);et=train[:,1].reshape(-1)
alpha,beta=np.linalg.lstsq(np.column_stack([np.ones(len(et)),et]),xt,rcond=None)[0]
assert np.isfinite([alpha,beta]).all()
def stable(z):
    R=[]
    for h in np.split(z,[7,15],axis=1):
       r=np.sqrt((h*h).sum(axis=1));R.extend([np.divide(h.sum(axis=1),r,out=np.zeros(len(r)),where=r>0),(h>0).mean(axis=1)])
    return np.column_stack(R)
def mats(P):
    x,v=P[:,0],P[:,1];w=x-alpha-beta*v
    z=[stable(g) for g in (x,v,w)]
    return dict(BTC=z[0],ETH=z[1],residual=z[2],BTC_ETH=np.column_stack(z[:2]),ETH_residual=np.column_stack(z[1:]))
Xa,Xc=mats(train),mats(evals)
ix=np.asarray(ix,int); Y=y[ix];Q=fbase[ix]
def ba(p,q):return float((np.mean(p[q]==True)+np.mean(p[~q]==False))/2)
res=dict(n=len(ix),train=len(Y0),dropped=dropped,beta=float(beta),r2=float(1-np.var(xt-alpha-beta*et)/np.var(xt)),twin=ba(Q,Y),arms={},sources=[bmeta,emeta])
for name,X in Xa.items():
    sc=StandardScaler().fit(X)
    mod=LogisticRegression(C=1,tol=1e-8,max_iter=500).fit(sc.transform(X),Y0)
    p=mod.predict_proba(sc.transform(Xc[name]))[:,1]
    d=(p>.5)==Y
    repair=d&(Q!=Y);damage=~d&(Q==Y)
    G=fbase.copy();G[ix]=p>.5
    res['arms'][name]=dict(ba=ba(p>.5,Y),brier=float(np.mean((p-Y)**2)),rep=int(repair.sum()),harm=int(damage.sum()),glob=ba(G,y))
print(json.dumps(res))
