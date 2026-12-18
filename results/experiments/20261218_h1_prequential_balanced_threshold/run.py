"""Locked causal H1 threshold recalibration; only 2019–2021."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
import pandas as pd
root, bank=map(Path,sys.argv[1:3])
def sha(p):
 with open(p,"rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
assert sha(bank)=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
at=lambda y:int(np.datetime64(f"{y}-01-01","s").astype(int))
with np.load(bank,allow_pickle=False) as z:
 t=z["t"]
 assert t.max()<at(2022)
 y,cut,prior=(z[k] for k in ("y","cut","prior"))
keep=t>=at(2019)
t,y,cut,prior=(x[keep] for x in (t,y,cut,prior))
assert (np.diff(t)>0).all() and (t%3600==0).all()
dev=t<at(2020); mon=~dev
assert dev.sum()==8760 and mon.sum()==17520
files={};parts=[]
for yr in range(2019,2022):
 p=root/"input"/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
 files[p.name]=sha(p)
 a=pd.read_csv(p,usecols=["datetime_utc","close"])
 ts=pd.to_datetime(a.pop("datetime_utc"),utc=True).astype("int64").to_numpy()//10**9
 assert (np.diff(ts)>0).all() and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 parts.append(a.close.set_axis(ts))
cl=pd.concat(parts)
start=cl.reindex(t[mon]-3660).to_numpy();target=cl.reindex(t[mon]-60).to_numpy()
assert np.isfinite(start).all() and np.isfinite(target).all() and np.array_equal(target>start,y[mon])
def logit(p):
 p=np.clip(p,1e-6,1-1e-6)
 return np.log(p/(1-p))
th=np.array([0,-.15,.15,-.30,.30,-.45,.45])
vote=(logit(cut)-logit(prior))[:,None]>th
def tables(labels):
 x=np.c_[labels,(~labels),vote*labels[:,None],(~vote)*(~labels)[:,None]].astype(int)
 return np.vstack([np.zeros(x.shape[1],int),x.cumsum(0)])
def balanced(x):
 if x[0]==0 or x[1]==0:return None
 return 50*(x[2:9]/x[0]+x[9:]/x[1])
def select(scores):
 return int(np.flatnonzero(np.isclose(scores,scores.max(),rtol=0,atol=1e-12))[0])
def actions(labels,delay):
 c=tables(labels)
 ref=balanced(c[int(dev.sum())]); fixed=select(ref)
 choices=[]
 for ix in np.flatnonzero(mon):
  origin=t[ix]-3600
  end=np.searchsorted(t,origin-delay,side="right")
  assert end<=ix
  recent=balanced(c[end]-c[max(0,end-336)])
  choices.append(fixed if recent is None else select((ref+recent)/2))
 return np.array(choices),fixed
act,fixed=actions(y,0);dly,_=actions(y,86400)
ym=y.copy(); ix=np.flatnonzero(mon)[80];ym[ix:]=~ym[ix:]
assert np.array_equal(actions(ym,0)[0][:81],act[:81])
Y=y[mon];tm=t[mon];base=cut[mon]>prior[mon]
assert np.array_equal(vote[mon,0],base)
pred={"CUT":base,"fixed_2019":vote[mon,fixed],"online":vote[mon][np.arange(len(Y)),act],"delay_24h":vote[mon][np.arange(len(Y)),dly]}
def ba(p,q):
 return 50*(np.mean(p[q])+np.mean(~p[~q]))
def assess(p):
 weeks=(tm-tm[0])//604800;n=int(weeks.max())+1
 cells=np.array([np.bincount(weeks,weights=w,minlength=n) for w in
   [Y,~Y,(p.astype(int)-base)*Y,(base.astype(int)-p)*(~Y)]])
 sample=np.random.default_rng(34151).integers(0,n,(2000,n))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 return dict(ba=ba(p,Y),lower=float(np.quantile(50*(dp/yp+dn/yn),.05)),
  by_year={j:ba(p[(tm>=at(j))&(tm<at(j+1))],Y[(tm>=at(j))&(tm<at(j+1))]) for j in (2020,2021)},
  flips=int((p!=base).sum()),repairs=int(((p==Y)&(base!=Y)).sum()),harms=int(((p!=Y)&(base==Y)).sum()))
print(json.dumps(dict(dev=int(dev.sum()),monitor=int(mon.sum()),labels_independently_verified=True,
 input_sha256=files, bank_sha256=sha(bank),thresholds=th.tolist(),fixed_threshold=float(th[fixed]),
 online_counts=np.bincount(act,minlength=len(th)).tolist(),delay_counts=np.bincount(dly,minlength=len(th)).tolist(),
 results={k:assess(p) for k,p in pred.items()}),indent=2))
