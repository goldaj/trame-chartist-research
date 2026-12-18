"""Exact decomposition of the same frozen token outputs, in natural log units."""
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
A=target[de]; D=(A>=4).astype(int); S=A%4; ii=np.arange(len(A))
assert int(tr.sum())==1459 and int(de.sum())==1459
base={"unconditional":1.8783713648087514,"latest":1.8449365492980447,
      "unordered":1.8530452547357135,"ordered":1.8665924156612521}
rows={}
for name,P in probs.items():
 assert np.allclose(P.sum(1),1) and (P>0).all()
 pv=P.reshape(-1,2,4);pd=pv.sum(axis=2);ps=pv.sum(axis=1)
 scoreD=-np.log(pd[ii,D]); scoreS=-np.log(pv[ii,D,S]/pd[ii,D]);score=-np.log(P[ii,A])
 assert np.allclose(score,scoreD+scoreS,rtol=0,atol=2e-15)
 assert abs(score.mean()-base[name])<1e-12
 rows[name]={"joint_nll":float(score.mean()),"direction_nll":float(scoreD.mean()),
  "shape_nll_conditioned_on_realized_direction":float(scoreS.mean()),
  "shape_top1":float(np.mean(np.argmax(ps,axis=1)==S)),
  "range_bit_accuracy":float(np.mean((ps[:,2:].sum(1)>.5)==(S>=2))),
  "close_location_bit_accuracy":float(np.mean((ps[:,[1,3]].sum(1)>.5)==(S%2==1))),
  "direction_brier":float(np.mean((pd[:,1]-D)**2))}
p=rows["unconditional"];differences={k:{i:p[i]-v[i] for i in ("joint_nll","direction_nll","shape_nll_conditioned_on_realized_direction")} for k,v in rows.items()}
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"bank_sha256":bh,"hashes":hashes,"rows":rows,"gain_nats_vs_marginal":differences},indent=2))
