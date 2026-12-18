"""Matched next-token and directional objective experiment on native bars."""
from pathlib import Path
import numpy as np
from decimal import Decimal
import sys,json,hashlib
def utc(d):return int(np.datetime64(d,"s").astype(int))
h=3600;B={}; hashes={};source={}
for a,b in (("2019-08","2019-09"),("2019-09","2019-10"),("2019-11","2019-12"),("2019-12","2020-01")):
 p=Path(sys.argv[1])/(a+".json");rb=p.read_bytes()
 hashes[a]=hashlib.sha256(rb).hexdigest(); x=json.loads(rb)["data"];assert x["pair"]=="BTC/USD"
 good=[]
 for row in x["ohlc"]:
  t=int(row["timestamp"]); assert t%h==0 and utc(a+"-01")<=t<utc(b+"-01") and t+h not in B
  o,hi,lo,c,v=[Decimal(row[k]) for k in ("open","high","low","close","volume")]
  assert all(q.is_finite() for q in (o,hi,lo,c,v)) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
  B[t+h]=(o,hi,lo,c);good.append(t)
 source[a]={"rows":len(good),"missing":(utc(b+"-01")-utc(a+"-01"))//h-len(good)}
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest(); assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"];assert t.max()<utc("2022-01-01")
 i=np.array([i for i,v in enumerate(t) if (utc("2019-08-01")<=v<utc("2019-10-01") or utc("2019-11-01")+h<=v<utc("2020-01-01"))
     and all(v-j*h in B for j in range(5))])
 t=t[i];y=z["y"][i];cut=z["cut"][i]>z["prior"][i]
tr=t<utc("2019-10-01");de=~tr
mid=float(np.median([np.log(float(B[j][1]/B[j][2])) for j in t[tr]]));assert mid>0
def token(j):
 o,hi,lo,c=B[j]; up=c>B[j-h][3]; wide=np.log(float(hi/lo))>mid; top=2*c>hi+lo
 return int(up)*4+int(wide)*2+int(top)
target=np.array([token(j) for j in t]);older=np.array([token(j-3*h) for j in t]);last=np.array([token(j-2*h) for j in t])
assert np.array_equal(target>=4,y)
m=(1+np.bincount(target[tr],minlength=8))/(8+int(tr.sum()))
def model(key):
 C=np.zeros((np.max(key)+1,8));np.add.at(C,(key[tr],target[tr]),1)
 return (C[key[de]]+12*m)/(C[key[de]].sum(1)[:,None]+12)
probs={"unconditional":np.tile(m,(int(de.sum()),1)),"latest":model(last),"unordered":model(8*np.minimum(older,last)+np.maximum(older,last)),
 "ordered":model(8*older+last)}
q=y[de]; ref=cut[de]; time=t[de]; j=(time-time[0])//604800; k=int(j.max())+1
idx=np.random.default_rng(9301).integers(0,k,(2000,k))
def direction(pred):
 a=pred.astype(int)-ref.astype(int)
 cells=np.array([np.bincount(j,weights=w,minlength=k) for w in [q,~q,a*q,-a*~q]])
 up,dn,dp,dm=cells[:,idx].sum(2)
 assert (up>0).all() and (dn>0).all()
 return {"direction_ba":50*(float(np.mean(pred[q]))+float(np.mean(~pred[~q]))),
  "repairs":int(((pred==q)&(ref!=q)).sum()),"harms":int(((pred!=q)&(ref==q)).sum()),
  "lower95_vs_CUT_pp":float(np.quantile(50*(dp/up+dm/dn),.05))}
res={"CUT":direction(ref)}
for n,P in probs.items():
 assert np.allclose(P.sum(1),1) and (P>0).all()
 res[n]=direction(P[:,4:].sum(1)>.5)|{"multiclass_top1":float(np.mean(np.argmax(P,axis=1)==target[de])),
      "multiclass_nll":float(-np.log(P[np.arange(len(P)),target[de]]).mean())}
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"train_median_intrabar_log_span":mid,"hashes":hashes,"bank_sha256":bh,"rows":res},indent=2))
