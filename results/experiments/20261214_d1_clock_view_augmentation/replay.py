"""Use official hourly Binance archives + adjacent CHECKSUM and frozen TWIN."""
import csv, hashlib, io, json, math, sys, zipfile
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
x1,ref=map(Path,sys.argv[1:])
a,b=1483228800,1640995200
assert hashlib.sha256(ref.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
def read(path,symbol):
    out={}; bad=0; raw=0; files=[]
    for f in sorted(path.glob(symbol+"-1h-20??-??.zip")):
       if int(f.name.split("-")[2]) not in range(2017,2022):continue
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
    assert len(files)>=48
    return out,dict(bad=bad,rows=raw,files=files)
B,meta=read(x1,"BTCUSDT")
r=np.load(ref); t=r["t"];assert (t<b).all() and (t%86400==0).all()
y=r["y"];fbase=r["additive"]>r["prior"]; cut=1546300800
def feat(D,o):
    times=range(o-86400,o-3600,3600)
    if not all(j in D for j in times):return None
    ret=np.array([math.log(D[j][1]/D[j][0]) for j in times])
    out=[]
    for z in (ret[1:],ret[:-1]):
       x=[]
       for g in np.split(z,[7,14]):
          sd=math.sqrt(g@g)
          x.extend([g.sum()/sd if sd else 0,np.mean(g>0)])
       out.append(x)
    return out
S=[[],[]];Y0=[];ix=[];dropped=[0,0]
for i,tt in enumerate(t):
    ta=int(tt);o=ta-86400
    if not (ta<cut or o>=cut):continue
    view=feat(B,o)
    g=int(o>=cut)
    if view is None:dropped[g]+=1;continue
    S[g].append(view)
    if g:Y0.append(None);ix.append(i)
    else:Y0.append(y[i])
train=np.asarray(S[0]);test=np.asarray(S[1]);ix=np.asarray(ix,int)
yt=np.asarray(Y0[:len(train)],bool); Y=y[ix];Q=fbase[ix]
assert (t[ix]-86400>=cut).all()
sc=StandardScaler().fit(train[:,0]); X,Z,C,D=(sc.transform(k) for k in (train[:,0],train[:,1],test[:,0],test[:,1]))
def fit(U,v,weight):
    return LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(U,v,sample_weight=np.full(len(v),weight))
m0=fit(X,yt,1);m1=fit(Z,yt,1);m2=fit(np.vstack([X,Z]),np.tile(yt,2),.5)
r0=m0.predict_proba(C)[:,1]; r1=m1.predict_proba(C)[:,1]; r2=m2.predict_proba(C)[:,1]; blend=(r0+m1.predict_proba(D)[:,1])*.5
def ba(p,q):return float((np.mean(p[q]==True)+np.mean(p[~q]==False))/2)
res=dict(n=len(ix),train=len(yt),dropped=dropped,twin=ba(Q,Y),arms={},source=meta)
g=np.unique((t[ix]-86400).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
boot=np.random.default_rng(20261214).integers(g.max()+1,size=(2048,g.max()+1))
den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
for name,p in (("recent",r0),("early",r1),("aug",r2),("blend",blend)):
    call=p>.5
    delta=(call==Y).astype(int)-(Q==Y).astype(int)
    accum=np.stack([np.bincount(g,weights=delta*(Y==s)) for s in (False,True)])
    ci=np.quantile(.5*(accum[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975])
    res['arms'][name]=dict(ba=ba(call,Y),brier=float(np.mean((p-Y)**2)),rep=int(sum(delta>0)),harm=int(sum(delta<0)),ci=ci.tolist())
print(json.dumps(res))
