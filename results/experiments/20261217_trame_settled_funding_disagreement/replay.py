import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

root=Path(sys.argv[1])
def ts(d):return int(np.datetime64(d,'s').astype(int))
F=[];files={}
for yr in (2020,2021):
 for m in range(1,13):
  fn=f'BTCUSDT-fundingRate-{yr}-{m:02}.zip'
  f=root/'funding_sources'/fn
  dig=(f.parent/(fn+'.CHECKSUM')).read_text().split()[0]
  assert hashlib.sha256(f.read_bytes()).hexdigest()==dig
  files[fn]=dig
  with zipfile.ZipFile(f) as z:
   assert len(z.namelist())==1
   with z.open(z.namelist()[0]) as g:
    for row in csv.DictReader(io.TextIOWrapper(g)):
     t=int(row['calc_time']); v=float(row['last_funding_rate'])
     assert t<1000*ts('2022-01-01') and np.isfinite(v)
     F.append((t,v))
F.sort()
times=np.array([a for a,_ in F]); vals=np.array([b for _,b in F])
assert np.all(np.diff(times)>0)
BANK=[
 ('H1','exotic115','cut','min15',3600,168,'a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'),
 ('D1','daily39','additive','daily',86400,28,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')]
def ba(x,y):return float((x[y].mean()+(~x[~y]).mean())/2)
results={}
for H,d,base,expert,step,block,digest in BANK:
 f=root/d/'private_predictions.npz'; assert hashlib.sha256(f.read_bytes()).hexdigest()==digest
 z=np.load(f); t=z['t']; assert t.max()<ts('2022-01-01')
 o=t-step; cutoff=1000*(o-3600)
 ix=np.searchsorted(times,cutoff,side='right')-1
 j=np.maximum(2,ix)
 valid=(ix>=2)&(times[j]-times[j-1]<=57600000)&(times[j-1]-times[j-2]<=57600000)&(cutoff-times[j]<=57600000)&(o>=ts('2020-01-01'))
 j=j[valid]; o=o[valid]; age=(1000*o-times[j])/3600000
 assert age.min()>=1
 a=z[base][valid]-z['prior'][valid]; b=z[expert][valid]-z['prior'][valid]; p=a>0;e=b>0;y=z['y'][valid].astype(bool)
 xt=np.column_stack([np.abs(a),np.abs(b),p])
 X=[xt,np.column_stack([xt,age]),np.column_stack([xt,age,vals[j],vals[j]-vals[j-1],(vals[j]+vals[j-1]+vals[j-2])/3])]
 train=o<ts('2021-01-01'); test=~train; diss=p!=e; i=train&diss; k=test&diss; pt=p[test]; yt=y[test]; mid=o[test]>=ts('2021-07-01')
 w=np.where(y[i],train.sum()/(2*y[train].sum()),train.sum()/(2*(~y[train]).sum()))
 Q=[]
 for x in X:
  sc=StandardScaler().fit(x[i])
  model=LogisticRegression(C=1,max_iter=500).fit(sc.transform(x[i]),(e==y)[i],sample_weight=w)
  flip=model.predict_proba(sc.transform(x[k]))[:,1]>.5
  pred=pt.copy(); pred[k[test]]=np.where(flip,e[k],p[k]); Q.append(pred)
 rng=np.random.default_rng(20261217); n=len(yt); draw=[]
 for _ in range(1000):
  a=((rng.integers(0,n,(n+block-1)//block)[:,None]+np.arange(block))%n).ravel()[:n]
  if yt[a].any() and (~yt[a]).any():draw.append(a)
 def delta(x,b):
  return dict(delta=ba(x,yt)-ba(b,yt),ci=np.quantile([ba(x[i],yt[i])-ba(b[i],yt[i]) for i in draw],[.025,.975]).tolist(),half=[ba(x[a],yt[a])-ba(b[a],yt[a]) for a in (~mid,mid)])
 def report(x):
  return dict(ba=ba(x,yt),repair=int(((x==yt)&(pt!=yt)).sum()),harm=int(((x!=yt)&(pt==yt)).sum()),vs_baseline=delta(x,pt),vs_price=delta(x,Q[0]))
 results[H]=dict(n=[int(train.sum()),int(test.sum())],eligible=[int(i.sum()),int(k.sum())],base=ba(pt,yt),price=report(Q[0]),clock=report(Q[1]),funding=report(Q[2]))
print(json.dumps(dict(receipts=len(F),sha=files,results=results),indent=2))
