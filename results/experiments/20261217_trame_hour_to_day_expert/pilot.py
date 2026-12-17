"""Use only forecasts issued by the daily origin, never hourly outcomes."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

root=Path(sys.argv[1])
def load(folder,sha,content_sha=None):
 f=root/folder/'private_predictions.npz'
 actual=hashlib.sha256(f.read_bytes()).hexdigest()
 z=np.load(f)
 if actual!=sha:
  # The public D1 TWIN metrics pin the logical array fingerprint.
  # Verify keys, order and all array bytes rather than the NPZ container.
  assert content_sha is not None
  fp=hashlib.sha256()
  for k in z.files:
   fp.update(k.encode());fp.update(z[k].tobytes())
  assert fp.hexdigest()==content_sha
 print(f'{folder}: container_sha256={actual}',file=sys.stderr)
 assert (np.diff(z['t'])>0).all() and z['t'].max()<int(np.datetime64('2022-01-01','s').astype(int))
 return z
h=load('exotic115','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01')
d=load('daily39','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383','9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0')
H=3600;DAY=24*H
hs=h['cut']-h['prior'];he=h['min15']-h['prior']
F=np.c_[hs,he,np.abs(hs),np.abs(he),(hs>0)!=(he>0)]
issued=h['t']-H
ages={int(t):i for i,t in enumerate(issued)}
I=[];X0=[];X1=[]
for i,t in enumerate(d['t']):
 o=int(t)-DAY
 issued_window=range(o-23*H,o+H,H)
 if any(t not in ages for t in issued_window):continue
 j=np.array([ages[t] for t in issued_window])
 assert len(j)==24 and issued[j].max()==o and np.all(issued[j]<=o)
 z=F[j]
 if not np.isfinite(z).all():continue
 I.append(i);X0.append(z.mean(0));X1.append(z[12:].mean(0)-z[:12].mean(0))
I=np.array(I);T=d['t'][I];Y=d['y'][I].astype(bool)
s=d['additive'][I]-d['prior'][I];e=d['daily'][I]-d['prior'][I]
A=s>0;B=e>0;D=A!=B
def ts(s):return int(np.datetime64(s,'s').astype(int))
tr=T<ts('2020-01-01');te=~tr;Y0=Y[te];A0=A[te]; outputs={'twin':A0}
x=np.c_[abs(s),abs(e),A]
for k,xx in [('margin',x),('unordered',np.c_[x,X0]),('ordered',np.c_[x,X0,X1])]:
 sc=StandardScaler().fit(xx[tr&D])
 m=LogisticRegression(C=1,max_iter=500).fit(sc.transform(xx[tr&D]),(B==Y)[tr&D])
 p=A0.copy();p[D[te]]=np.where(m.predict_proba(sc.transform(xx[te&D]))[:,1]>.5,B[te&D],A[te&D])
 outputs[k]=p
def ba(p,q):return float((p[q].mean()+(~p[~q]).mean())/2)
years=[T[te]<ts('2021-01-01'),T[te]>=ts('2021-01-01')]
rng=np.random.default_rng(20261217);boot=[]
for _ in range(1000):
 ii=[] 
 for y in years:
  idx=np.flatnonzero(y);n=len(idx)
  u=((rng.integers(0,n,(n+13)//14)[:,None]+np.arange(14))%n).ravel()[:n]
  ii.extend(idx[u])
 boot.append(np.asarray(ii))
def delta(a,b):
 return dict(full=ba(a,Y0)-ba(b,Y0),year=[ba(a[y],Y0[y])-ba(b[y],Y0[y]) for y in years],
 ci=np.quantile([ba(a[i],Y0[i])-ba(b[i],Y0[i]) for i in boot],[.025,.975]).tolist())
print(json.dumps(dict(n=[int(tr.sum()),int(te.sum())],switchable=[int((tr&D).sum()),int((te&D).sum())],by_year=[int(x.sum()) for x in years],
 results={k:dict(ba=ba(p,Y0),repairs=int(((p==Y0)&(A0!=Y0)).sum()),harms=int(((p!=Y0)&(A0==Y0)).sum()),
 vs_twin=delta(p,A0),vs_unordered=delta(p,outputs['unordered'])) for k,p in outputs.items()}),indent=2))
