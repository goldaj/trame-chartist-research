"""Replace token direction marginal with fixed CUT; change structure only."""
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
 t=t[i];y=z["y"][i];p_cut=z["cut"][i];prior=z["prior"][i];cut=p_cut>prior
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
A=target[de];Y=y[de]; S=A%4; ii=np.arange(len(A))
assert int(tr.sum())==1459 and int(de.sum())==1459
def logit(q):
 z=np.clip(q,1e-6,1-1e-6);return np.log(z/(1-z))
p=1/(1+np.exp(-(logit(p_cut[de])-logit(prior[de]))))
assert np.array_equal(p>.5,cut[de])
D=np.c_[1-p,p]
result={}
for name,P in probs.items():
 parts=P.reshape(-1,2,4); olddir=parts.sum(2);conditional=parts/olddir[:,:,None]
 assert np.allclose(conditional.sum(2),1,rtol=0,atol=1e-14)
 new=conditional*D[:,:,None];d=new.sum(2)
 assert np.allclose(d,D,rtol=0,atol=1e-14)
 # For exact ties use the authoritative locked direction, guard that sums do not change it.
 non_tie=np.abs(p-.5)>1e-12
 assert np.array_equal((d[:,1]>.5)[non_tie],cut[de][non_tie])
 old_joint=-np.log(P[ii,A])
 joint=new.reshape(-1,8);shape=new.sum(1)
 result[name]={"token_accuracy":float(np.mean(np.argmax(joint,axis=1)==A)),
    "joint_nll":float(-np.log(joint[ii,A]).mean()),"before_lock_token_accuracy":float(np.mean(np.argmax(P,axis=1)==A)),
    "before_lock_joint_nll":float(old_joint.mean()),
    "range_accuracy":float(np.mean((shape[:,2:].sum(1)>.5)==(S>=2))),
    "close_placement_accuracy":float(np.mean((shape[:,[1,3]].sum(1)>.5)==(S%2==1))),
    "dir_brier":float(np.mean((p-Y)**2)),"dir_flips":int(((p>.5)!=cut[de]).sum()),
    "dir_balanced":50*(float(np.mean(cut[de][Y]))+float(np.mean(~cut[de][~Y])))}
assert len({v["dir_brier"] for v in result.values()})==1
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"direction_ties":int((p==.5).sum()),
  "hashes":hashes,"bank_sha256":bh,"rows":result},indent=2))
