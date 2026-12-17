"""One-market FX direction pilot, with clock and unsigned controls."""
import gzip,hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import brentq
fx,bank=map(Path,sys.argv[1:3])
raw=gzip.decompress(fx.read_bytes())
assert hashlib.sha256(raw).hexdigest()=='d1a384fb0c65c0e67a11a36398f8a2910db4b50d39c35af7e6cf2ca9f19fa6e6'
assert hashlib.sha256(bank.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
v=np.frombuffer(raw,dtype='uint8')
assert len(v)==43824 and np.sum(v!=255)==27557
z=np.load(bank); t=z['t']; y=z['y'].astype(bool); base=z['cut']>z['prior']
at=lambda yr:int(np.datetime64(f'{yr}-01-01','s').astype(int))
assert t.min()>=at(2017) and t.max()<at(2022)
origin=t-3600
j=(origin-7200-at(2017))//3600
in_bounds=(j>=0)&(j<len(v))
p=np.full(len(j),255,np.uint8);p[in_bounds]=v[j[in_bounds]]
g=p!=255; x=p.astype(float)-127
tr=g&(t<at(2020));te=t>=at(2020)
clock=(origin//3600)%168
mu=np.divide(np.bincount(clock[tr],weights=x[tr],minlength=168),
             np.maximum(1,np.bincount(clock[tr],minlength=168)))
clock_mean=mu[clock]
off=logit(z['cut'])-logit(z['prior']);assert np.array_equal(off>0,base)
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
print(json.dumps({k:score(f) for k,f in [
 ('signed',x),('magnitude',np.abs(x)),('calendar_demeaned',x-clock_mean)]},indent=2))
