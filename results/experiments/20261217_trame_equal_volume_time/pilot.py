"""Paired H+1 equal-duration versus equal-volume segmentation."""
import csv,gzip,hashlib,json,sys
from datetime import datetime
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

root=Path(sys.argv[1])
def ts(s):return int(np.datetime64(s,'s').astype(int))
Y17,Y20,Y21,Y22=map(ts,('2017-01-01','2020-01-01','2021-01-01','2022-01-01'))
fp=root/'exotic115/private_predictions.npz'
assert hashlib.sha256(fp.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(fp)
P={};V={};last=-1; prefix_hash=hashlib.sha256()
with gzip.open(root/'input/BTCUSD_bitstamp_hourly_2012-2026.csv.gz','rt',encoding='utf-8',newline='') as f:
 header=next(f)
 assert header.strip().split(',')[:6]==['datetime_utc','open','high','low','close','volume']
 for line in f:
  if line[:4]>='2022':break
  row=next(csv.reader([line])); t=int(datetime.fromisoformat(row[0]).timestamp())
  assert t>last and t%3600==0 and row[0].endswith('+00:00');last=t
  if t+3600>=Y22:continue
  prefix_hash.update(line.encode())
  close=float(row[4])
  if close>0 and np.isfinite(close):P[t]=close;V[t]=float(row[5])
I=[];X=[];Xv=[];time=[]
for i,t0 in enumerate(z['t']):
 t=int(t0)
 if not Y17<=t<Y22:continue
 # Frozen t is label CLOSE, not CSV bar OPEN (see censor.py).
 stamps=range(t-26*3600,t,3600)
 if any(a not in P for a in stamps):continue
 raw=np.asarray([P[a] for a in stamps])
 if raw[-1]==raw[-2]:continue
 assert (raw[-1]>raw[-2])==bool(z['y'][i])
 rr=np.diff(np.log(raw[:-1]))
 vol=np.array([V[s] for s in list(stamps)[1:-1]])
 if not np.all(np.isfinite(vol)) or min(vol)<=0:continue
 assert len(rr)==len(vol)==24
 cv=np.r_[0,np.cumsum(vol)]
 cr=np.r_[0,np.cumsum(rr)]
 vb=np.diff(np.interp(np.linspace(0,cv[-1],5),cv,cr))
 tb=rr.reshape(4,6).sum(1)
 assert abs(vb.sum()-tb.sum())<1e-12
 def norm(x):
  d=np.abs(x).sum()
  return x/d if d else np.zeros(4)
 X.append(norm(tb));Xv.append(norm(vb))
 I.append(i);time.append(t)
X=np.asarray(X);Xv=np.asarray(Xv);T=np.asarray(time);I=np.asarray(I);Y=z['y'][I];tr=T<Y20;te=~tr
A0=z['cut'][I]-z['prior'][I];B0=z['min15'][I]-z['prior'][I]
A=A0>0;B=B0>0;D=A!=B
margins=np.column_stack([np.abs(A0),np.abs(B0),A])
ref=A[te];target=Y[te];mon=T[te];outputs={'cut':ref}
for k,xx in [('margin',margins),('time',np.c_[margins,X]),('volume',np.c_[margins,Xv])]:
 s=StandardScaler().fit(xx[tr&D]); reg=LogisticRegression(C=1,max_iter=500).fit(s.transform(xx[tr&D]),(B==Y)[tr&D])
 q=ref.copy(); mask=D[te]
 q[mask]=np.where(reg.predict_proba(s.transform(xx[te&D]))[:,1]>.5,B[te&D],A[te&D])
 outputs[k]=q
def ba(P,Q):
 assert Q.any() and (~Q).any()
 return float((P[Q].mean()+(~P[~Q]).mean())/2)
years=[mon<Y21,mon>=Y21]
bins=[[np.flatnonzero(h&(mon//604800==w)) for w in np.unique(mon[h]//604800)] for h in years]
rng=np.random.default_rng(20261217);boot=[]
for _ in range(1000):
 boot.append(np.concatenate([g[w] for g in bins for w in rng.integers(len(g),size=len(g))]))
def delta(a,b):
 return dict(full=ba(a,target)-ba(b,target),year=[ba(a[h],target[h])-ba(b[h],target[h]) for h in years],
  ci=np.quantile([ba(a[i],target[i])-ba(b[i],target[i]) for i in boot],[.025,.975]).tolist())
print(json.dumps(dict(n=[int(tr.sum()),int(te.sum())],train_mix=int((tr&D).sum()),monitor_mix=int((te&D).sum()),
  pairs_by_year=[int(k.sum()) for k in years],label_alignment='all eligible nonflat direction labels asserted',
  pre2022_consumed_prefix_sha256=prefix_hash.hexdigest(),results={k:dict(ba=ba(q,target),
  repairs=int(((q==target)&(ref!=target)).sum()),harms=int(((q!=target)&(ref==target)).sum()),
  versus_cut=delta(q,ref),versus_time=delta(q,outputs['time'])) for k,q in outputs.items()}),indent=2))
