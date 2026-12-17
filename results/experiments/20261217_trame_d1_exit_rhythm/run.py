"""Fixed next-day first-exit-rhythm test, with sequence controls."""
import hashlib,json,sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
from scipy.optimize import brentq
root,bank=map(Path,sys.argv[1:3])
z=np.load(bank);h=hashlib.sha256()
for k in z.files:
 h.update(k.encode());h.update(z[k].tobytes())
assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
t=z['t']; y=z['y'].astype(bool); base=z['additive']>z['prior']
at=lambda yr:int(np.datetime64(f'{yr}-01-01','s').astype(int))
assert t.min()>=at(2017) and t.max()<at(2022) and np.all(t%86400==0)
bars={}
for yr in range(2016,2022):
 g=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz',usecols=['datetime_utc','open','close'])
 g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
 assert (g.t.diff().iloc[1:]>0).all() and (g.t%60==0).all()
 assert at(yr)<=g.t.min()<=g.t.max()<at(yr+1)
 assert np.isfinite(g).all().all() and (g.open>0).all() and (g.close>0).all()
 for day,f in g.groupby(g.t//86400*86400,sort=False):
  if len(f)==1440:
   p=np.log(f.close.to_numpy()); r=np.diff(np.r_[np.log(f.open.iloc[0]),p])
   bars[int(day)]=(r,max(1e-4,2*np.median(np.abs(p[15:]-p[:-15]))))
def token(r,b):
 a=0.; words=[]
 for v in r:
  a+=v
  if abs(a)>=b:
   words.append(1 if a>0 else -1);a=0.
 if not words:return 0.,0.,0
 return float(np.mean(words[-3:])-np.mean(words)),float(np.mean(words)),len(words)
vals=np.zeros((len(t),4)); g=np.zeros(len(t),bool); lengths=[]
for i,d in enumerate(t-2*86400):
 if d not in bars or d-86400 not in bars:continue
 r=bars[d][0]; b=bars[d-86400][1]; g[i]=True
 shuffle=np.random.default_rng(1731+int(d//86400)).permutation(r)
 v,s,m=token(r,b); vals[i]=v,s,token(r[::-1],b)[0],token(shuffle,b)[0]; lengths.append(m)
tr=g&(t<at(2020));te=t>=at(2020)
off=logit(z['additive'])-logit(z['prior']); assert np.array_equal(off>0,base)
def score(feature):
 f=(feature-feature[tr].mean())/feature[tr].std()
 def dg(b):return np.sum(f[tr]*(expit(off[tr]+b*f[tr])-y[tr]))+b
 beta=brentq(dg,-100,100)
 pred=np.where(g,(off+f*beta)>0,base)
 d=(pred==y).astype(int)-(base==y).astype(int)
 def measure(q):
  def ba(u):return 50*(u[q&y].mean()+(~u[q&~y]).mean())
  _,gid=np.unique(t[q]//604800,return_inverse=True)
  agg=lambda x:np.bincount(gid,weights=x[q])
  aa,bb,cc,dd=agg(d*y),agg(d*~y),agg(y),agg(~y)
  sample=np.random.default_rng(1731).integers(len(aa),size=(4096,len(aa)))
  b=50*(aa[sample].sum(1)/cc[sample].sum(1)+bb[sample].sum(1)/dd[sample].sum(1))
  return dict(n=int(q.sum()),active=int((q&g).sum()),repairs=int((q&(d>0)).sum()),
      harms=int((q&(d<0)).sum()),TWIN=ba(base),candidate=ba(pred),paired_ci=np.quantile(b,[.025,.975]).tolist())
 return dict(beta=beta,groups=[measure(q) for q in [te,(t>=at(2020))&(t<at(2021)),t>=at(2021),te&g]])
out={k:score(vals[:,i]) for i,k in enumerate(['chronological','whole_balance','reversed_returns','shuffled_returns'])}
out.update(train_complete=int(tr.sum()),monitor_complete=int((te&g).sum()),exit_count_quartiles=np.quantile(lengths,[.25,.5,.75]).tolist())
print(json.dumps(out,indent=2))
