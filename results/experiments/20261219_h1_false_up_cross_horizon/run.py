import hashlib, json, sys
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
D,H=86400,3600
def ts(s):return int(np.datetime64(s,"s").astype(int))
def logit(q):
 u=np.clip(q,1e-6,1-1e-6);return np.log(u/(1-u))
p=Path(sys.argv[1]);h=hashlib.sha256(p.read_bytes()).hexdigest()
assert h=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"];assert t.max()<ts("2022-01-01")
 y=z["y"];cut=z["cut"];prior=z["prior"]
with np.load(sys.argv[2],allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"];assert ticks.max()<ts("2022-01-01")
 daily=dict(zip(ticks,zip(z["y"],logit(z["additive"])-logit(z["prior"]))))
def current(v):return (v-2*H)//D*D
assert current(ts("2021-01-02"))==ts("2021-01-01")
assert current(ts("2021-01-02")+2*H)==ts("2021-01-02")
X=[];i=[]
for j,v in enumerate(t):
 o=v-H;k=current(v);assert k+H<=o<k+D+H
 if v<ts("2017-01-01") or k not in daily or k-7*D not in daily:continue
 a,m=daily[k];_,old=daily[k-7*D]
 i.append(j);X.append([logit(cut[j])-logit(prior[j]),a,m,old])
t=t[i];y=y[i];base=cut[i]>prior[i];X=np.asarray(X)
assert np.array_equal(X[:,0]>0,base)
de=t>=ts("2020-01-01");train=(~de)&base
assert de.sum()<=17520
q=y[de];ref=base[de]
def pred(x):
 prep=StandardScaler().fit(x[train]);x=prep.transform(x)
 f=LogisticRegression(C=1.,max_iter=1000,class_weight="balanced",random_state=7611).fit(x[train],y[train])
 return ref & (f.predict_proba(x[de])[:,1]>.5)
g=(t[de]-t[de][0])//(7*D);n=int(g[-1])+1;s=np.random.default_rng(7611).integers(0,n,(2000,n))
def measure(p,b):
 change=p.astype(int)-b.astype(int)
 stats=np.array([np.bincount(g,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
 up,down,rup,rdown=stats[:,s].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"BA":float(50*(p[q].mean()+(~p[~q]).mean())),
 "lower95_pp":float(np.quantile(50*(rup/up+rdown/down),.05)),
 "recall_up":float(p[q].mean()),"recall_not_up":float((~p[~q]).mean()),
 "repairs":int(((p==q)&(b!=q)).sum()),"harms":int(((p!=q)&(b==q)).sum())}
a=pred(X[:,:2]); b=pred(X[:,:3]);c=pred(X[:,[0,1,3]])
print(json.dumps({"train_CUT_up_only":int(train.sum()),"dev":int(de.sum()),"dev_CUT_up":int(ref.sum()),
 "vs_CUT":{k:measure(v,ref) for k,v in {"CUT":ref,"base":a,"daily_context":b,"stale_week":c}.items()},
 "vs_base":measure(b,a),"vs_stale":measure(b,c),"H1_sha256":h,"D1_logical_sha256":hh.hexdigest()},indent=2))
