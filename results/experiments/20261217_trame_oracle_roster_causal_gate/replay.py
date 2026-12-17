"""Frozen one-expert causal disagreement gate. All source forecasts are pre-2022."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

root=Path(sys.argv[1])
BANKS={
'H1':('exotic115','cut','min15',24,168,'a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'),
'D1':('daily39','additive','daily',7,28,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')}
def stamp(x): return int(np.datetime64(x,'s').astype(int))
def ba(p,y):return float((p[y].mean()+(~p[~y]).mean())/2)
def past_mean(x,width):
 c=np.r_[0,np.cumsum(x)]; i=np.arange(len(x)); lo=np.maximum(0,i-width)
 return (c[i]-c[lo]+1)/(i-lo+2)
out={}
for h,(folder,base,expert,short,long,sha) in BANKS.items():
 f=root/folder/'private_predictions.npz'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
 z=np.load(f); t=z['t']; y=z['y'].astype(bool); p=z[base]>z['prior']; e=z[expert]>z['prior']; d=p!=e
 assert (np.diff(t)>0).all() and t.max()<stamp('2022-01-01')
 # Labels indexed by target close; next forecast is formed on the previous
 # close. A prior label may enter at equality, never later.
 step=3600 if h=='H1' else 86400
 assert (np.diff(t)>=step).all()
 train=t<stamp('2020-01-01'); test=~train; yt=y[test]; pt=p[test]
 m=d&train; q=d&test
 w=np.where(y[m],train.sum()/(2*y[train].sum()),train.sum()/(2*(~y[train]).sum()))
 good=(e==y)
 recent=np.column_stack([past_mean((e==y).astype(float),k)-past_mean((p==y).astype(float),k) for k in (short,long)])
 features=np.column_stack([recent,np.abs(z[base]-z['prior']),np.abs(z[expert]-z['prior']),p,z['prior']])
 rng=np.random.default_rng(20261217)
 year=(t[test]>=stamp('2021-01-01'))
 bs=[]
 for _ in range(500):
  ix=((rng.integers(0,len(yt),(len(yt)+long-1)//long)[:,None]+np.arange(long))%len(yt)).ravel()[:len(yt)]
  if yt[ix].any() and (~yt[ix]).any():bs.append(ix)
 def metrics(pred):
  gain=lambda i: ba(pred[i],yt[i])-ba(pt[i],yt[i])
  return dict(ba=ba(pred,yt),delta=ba(pred,yt)-ba(pt,yt),flips=int((pred!=pt).sum()),repair=int(((pred==yt)&(pt!=yt)).sum()),harm=int(((pred!=yt)&(pt==yt)).sum()),year=[gain(a) for a in (~year,year)],ci=np.quantile([gain(i) for i in bs],[.025,.975]).tolist())
 result={}
 for label,X in [('recency',recent),('primary',features)]:
  scale=StandardScaler().fit(X[m])
  p1=LogisticRegression(C=1,max_iter=500).fit(scale.transform(X[m]),good[m],sample_weight=w)
  prob=p1.predict_proba(scale.transform(X[q]))[:,1]
  pred=pt.copy(); pred[q[test]]=np.where(prob>.5,e[q],p[q])
  result[label]=metrics(pred)
  if label=='primary':
   # Matched post hoc null: same flips per realized category (year and baseline direction),
   # random dates among eligible disagreements; not a deployable forecast.
   vals=[]
   for _ in range(500):
    v=pt.copy()
    for a in (~year,year):
     for b in (False,True):
      j=np.flatnonzero(a&(pt==b)&q[test])
      n=int(np.sum(pred[j]!=pt[j]))
      v[rng.choice(j,n,replace=False)]=not b
    vals.append(ba(v,yt)-ba(pt,yt))
   result['matched_null_quantiles']=np.quantile(vals,[.025,.5,.975]).tolist()
 out[h]=dict(n=[int(train.sum()),int(test.sum())],eligible=[int(m.sum()),int(q.sum())],base=ba(pt,yt),result=result)
print(json.dumps(out,indent=2))
