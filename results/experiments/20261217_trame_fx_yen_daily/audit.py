"""One-market FX direction pilot, with clock and unsigned controls."""
import gzip,hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import brentq
fx,bank=map(Path,sys.argv[1:3])
raw=gzip.decompress(fx.read_bytes())
assert hashlib.sha256(raw).hexdigest()=='d1a384fb0c65c0e67a11a36398f8a2910db4b50d39c35af7e6cf2ca9f19fa6e6'
z=np.load(bank)
h=hashlib.sha256()
for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
v=np.frombuffer(raw,dtype='uint8')
assert len(v)==43824 and np.sum(v!=255)==27557
t=z['t']; y=z['y'].astype(bool); base=z['additive']>z['prior']
at=lambda yr:int(np.datetime64(f'{yr}-01-01','s').astype(int))
assert t.min()>=at(2017) and t.max()<at(2022) and np.all(t%86400==0)
import datetime as dt
from zoneinfo import ZoneInfo
origin=t-86400
prior=origin-86400
vals=np.full((len(origin),2),np.nan)
for i,d in enumerate(prior):
 date=dt.datetime.fromtimestamp(int(d),dt.timezone.utc).date()
 for c,(tz,hour) in enumerate([('Asia/Tokyo',9),('America/New_York',9)]):
  st=int(dt.datetime(date.year,date.month,date.day,hour,tzinfo=ZoneInfo(tz)).timestamp())
  j=(st-at(2017))//3600
  if j<0 or j+6>len(v):continue
  assert st>=d and st+7*3600<=origin[i]
  w=v[j:j+6]
  if all(w!=255):vals[i,c]=np.sum(w.astype(float)-127)
g=np.isfinite(vals).all(1); tr=g&(t<at(2020));te=t>=at(2020)
vals[~g]=0
avg=vals.mean(1);contrast=vals[:,1]-vals[:,0]
off=logit(z['additive'])-logit(z['prior']);assert np.array_equal(off>0,base)
def score(feature):
 std=feature[tr].std();mean=feature[tr].mean(); f=(feature-mean)/std
 def dg(b):return np.sum(f[tr]*(expit(off[tr]+b*f[tr])-y[tr]))+b
 beta=brentq(dg,-100,100)
 pred=np.where(g,(off+f*beta)>0,base)
 d=(pred==y).astype(int)-(base==y).astype(int)
 def measure(q):
  n=int(q.sum())
  def ba(u):return 50*(u[q&y].mean()+(~u[q&~y]).mean())
  _,gid=np.unique(origin[q]//604800,return_inverse=True)
  agg=lambda x:np.bincount(gid,weights=x[q])
  aa,bb,cc,dd=agg(d*y),agg(d*~y),agg(y),agg(~y)
  sample=np.random.default_rng(12831).integers(len(aa),size=(4096,len(aa)))
  b=50*(aa[sample].sum(1)/cc[sample].sum(1)+bb[sample].sum(1)/dd[sample].sum(1))
  return dict(n=n,active=int((q&g).sum()),repairs=int((q&(d>0)).sum()),
      harms=int((q&(d<0)).sum()),cut_ba=ba(base),candidate_ba=ba(pred),
      paired_ci=np.quantile(b,[.025,.975]).tolist())
 return dict(beta=beta,train_n=int(tr.sum()),train_scale_bps=std,full_monitor=measure(te),
   common_monitor=[measure(q&g) for q in [te,(t>=at(2020))&(t<at(2021)),t>=at(2021)]])
def score_base(mask):
 return 50*(base[mask&y].mean()+(~base[mask&~y]).mean())
ref=te&g
groups={}
for i in np.flatnonzero(te):
 d=dt.datetime.fromtimestamp(int(origin[i]),dt.timezone.utc)
 key=(d.year,d.month,d.weekday())
 groups.setdefault(key,[]).append(i)
strata=[(np.array(ix),int(ref[ix].sum())) for ix in groups.values() if ref[ix].sum()>0]
rng=np.random.default_rng(12831)
b=[]
for _ in range(4096):
 mask=np.zeros(len(y),bool)
 for ix,n in strata:mask[rng.choice(ix,size=n,replace=False)]=True
 b.append(score_base(mask))
p=(1+sum(x>=score_base(ref) for x in b))/(len(b)+1)
out={k:score(f) for k,f in [
 ('signed_average',avg),('absolute_average',np.abs(avg)),('new_york_minus_tokyo',contrast)]}
out['coverage_only']={'n':int(ref.sum()),'rest_n':int((te&~g).sum()),'twin_on_complete':score_base(ref),
 'twin_on_other_days':score_base(te&~g),'matched_null_median':float(np.median(b)),
 'matched_null_interval':np.quantile(b,[.025,.975]).tolist(),'tail_fraction':p}
print(json.dumps(out,indent=2))
