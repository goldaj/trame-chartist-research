"""Predeclared civil-clock versus fixed-offset H+1 routing test."""
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
import hashlib, json, sys
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

p=Path(sys.argv[1])
digest=hashlib.sha256(p.read_bytes()).hexdigest()
assert digest=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(p)
t=z['t']; y=z['y']
def at(s):return int(np.datetime64(s,'s').astype(int))
Y17,Y20,Y21,Y22=map(at,('2017-01-01','2020-01-01','2021-01-01','2022-01-01'))
diff=np.diff(t)
assert t.min()==Y17 and t.max()<Y22 and (t%3600==0).all() and (diff>0).all()
assert int((diff//3600-1).sum())==24
A=z['cut']-z['prior'];B=z['min15']-z['prior'];a=A>0;b=B>0
assert np.isfinite(A+B).all()
D=a!=b; tr=t<Y20; te=~tr
utc=[datetime.fromtimestamp(int(x)-3600,tz=timezone.utc) for x in t]
NY=[x.astimezone(ZoneInfo('America/New_York')) for x in utc]
LN=[x.astimezone(ZoneInfo('Europe/London')) for x in utc]
NY0=[x.astimezone(timezone(timedelta(hours=-5))) for x in utc]
def code(s):
 return np.eye(8,dtype=int)[[x.hour//6+4*(x.weekday()>=5) for x in s]]
def dst(s):return np.array([bool(x.dst()) for x in s])
desync=(dst(NY)!=dst(LN))[te]
x=np.c_[abs(A),abs(B),a]
fixed=np.c_[code(NY0),code(utc)]; local=np.c_[code(NY),code(LN)]
arms={'CUT':a[te]}
for k,v in [('margin',x),('fixed',np.c_[x,fixed]),('civil',np.c_[x,local])]:
 train=tr&D
 s=StandardScaler().fit(v[train])
 m=LogisticRegression(C=1,max_iter=500).fit(s.transform(v[train]),(b==y)[train])
 q=a[te].copy()
 q[D[te]]=np.where(m.predict_proba(s.transform(v[te&D]))[:,1]>.5,b[te&D],a[te&D])
 arms[k]=q
y=y[te];tm=t[te];ys=[tm<Y21,tm>=Y21]
def ba(p,y):return float((p[y].mean()+(~p[~y]).mean())*50)
bins=[[np.flatnonzero(h&(tm//604800==w)) for w in np.unique(tm[h]//604800)] for h in ys]
rng=np.random.default_rng(20261217)
boot=[np.concatenate([g[w] for g in bins for w in rng.integers(len(g),size=len(g))]) for _ in range(2000)]
def contrast(a,b):
 return dict(pooled=ba(a,y)-ba(b,y),year=[ba(a[h],y[h])-ba(b[h],y[h]) for h in ys],
  ci=np.quantile([ba(a[j],y[j])-ba(b[j],y[j]) for j in boot],[.025,.975]).tolist(),
  mismatch=ba(a[desync],y[desync])-ba(b[desync],y[desync]))
base=arms['CUT']
print(json.dumps(dict(bank_sha256=digest,missing_frozen_hours=int((diff//3600-1).sum()),train=int(tr.sum()),monitor=int(te.sum()),monitor_mismatch=int(desync.sum()),
 monitor_clock_token_changed=int(((fixed!=local).any(axis=1)&te).sum()),
 results={k:dict(ba=ba(q,y),year=[ba(q[h],y[h]) for h in ys],repairs=int(((q==y)&(base!=y)).sum()),
 harms=int(((q!=y)&(base==y)).sum()),versus_CUT=contrast(q,base)) for k,q in arms.items()},
 civil_versus_fixed=contrast(arms['civil'],arms['fixed'])),indent=2))
