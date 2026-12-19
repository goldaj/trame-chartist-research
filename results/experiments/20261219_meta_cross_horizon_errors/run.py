import hashlib, json, sys
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
D=86400;H=3600
def ts(s):return int(np.datetime64(s,"s").astype(int))
p=Path(sys.argv[1]); h=hashlib.sha256(p.read_bytes()).hexdigest()
assert h=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"];assert t.max()<ts("2022-01-01")
 hour={v:(bool(y),bool(a>b)) for v,y,a,b in zip(t,z["y"],z["cut"],z["prior"])}
C={}
for yr in range(2017,2022):
 obj=json.loads((Path(sys.argv[3] if yr<2020 else sys.argv[4])/f"{yr}.json").read_bytes())["data"];assert obj["pair"]=="BTC/USD"
 for row in obj["ohlc"]:
  t=int(row["timestamp"]);assert ts(f"{yr}-01-01")<=t<ts(f"{yr+1}-01-01") and t%D==0 and t not in C
  C[t]=float(row["close"])
def sample(source,origin):
 t=[origin-j*H for j in range(1,25)]
 if not all(j in source for j in t):return None
 z=np.array([source[j] for j in t]);return float(z[:,0].mean()),float(z[:,1].mean()),float((z[:,0]!=z[:,1]).mean())
f={j*H:(False,False) for j in range(25)}; g=f|{24*H:(True,False),25*H:(True,True)}
assert sample(f,24*H)==sample(g,24*H)
def logit(q):
 u=np.clip(q,1e-6,1-1e-6);return np.log(u/(1-u))
with np.load(sys.argv[2],allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<ts("2022-01-01")
 feat=[];t=[]; y=[];base=[];eligible=0
 for v,q,a,b in zip(ticks,z["y"],z["additive"],z["prior"]):
  if v<ts("2017-01-01")+2*D:continue
  eligible+=v>=ts("2020-01-01")
  o=v-D;s=sample(hour,o);old=sample(hour,o-7*D)
  if s is None or old is None:continue
  assert q==(C[v-D]>C[v-2*D])
  feat.append([logit(a)-logit(b),s[0],s[1],s[2],old[2]]);t.append(v);y.append(q);base.append(a>b)
t=np.array(t); y=np.array(y); base=np.array(base)
X=np.array(feat);tr=t<ts("2020-01-01");de=~tr;q=y[de];ref=base[de]
def pred(x):
 prep=StandardScaler().fit(x[tr]);x=prep.transform(x)
 f=LogisticRegression(C=1.,max_iter=1000,class_weight="balanced",random_state=20219).fit(x[tr],y[tr])
 return f.predict_proba(x[de])[:,1]>.5
g=(t[de]-t[de][0])//(7*D);n=int(g[-1])+1;s=np.random.default_rng(20219).integers(0,n,(2000,n))
def measure(p,b):
 change=p.astype(int)-b.astype(int)
 stats=np.array([np.bincount(g,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
 up,down,rup,rdown=stats[:,s].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"BA":float(50*(p[q].mean()+(~p[~q]).mean())),
 "lower95_pp":float(np.quantile(50*(rup/up+rdown/down),.05)),
 "repairs":int(((p==q)&(b!=q)).sum()),"harms":int(((p!=q)&(b==q)).sum())}
a=pred(X[:,:3]); b=pred(X[:,:4]);c=pred(X[:,[0,1,2,4]])
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"excluded_dev":int(eligible-de.sum()),
 "vs_TWIN":{k:measure(v,ref) for k,v in {"TWIN":ref,"content":a,"errors":b,"stale_errors":c}.items()},
 "vs_content":measure(b,a),"vs_stale":measure(b,c),"H1_sha256":h,"D1_logical_sha256":hh.hexdigest()},indent=2))
