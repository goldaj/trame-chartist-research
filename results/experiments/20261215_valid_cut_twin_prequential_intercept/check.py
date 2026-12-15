from pathlib import Path
from hashlib import sha256
import json,numpy as np
from datetime import datetime,timezone
D=86400
PIN={"H1":("exotic54/private_predictions.npz","cut","ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",3600),"D1":("daily39/private_predictions.npz","additive","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383",D)}
def start(y):
 return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def correction(t,r,h,t0,delay=0,length=90*D):
 avail=t0-h-delay
 lo=np.searchsorted(t,avail-length,side="right")
 hi=np.searchsorted(t,avail,side="right")
 assert np.all(hi>=lo) and np.all(t[hi[hi>0]-1]<=avail[hi>0])
 pref=np.r_[0,np.cumsum(r)]
 return np.divide(pref[hi]-pref[lo],hi-lo,out=np.zeros(len(t0)),where=hi>lo),hi-lo
def test_prefix():
 t=np.arange(1,12)*D; r=np.arange(11.)/20
 a,_=correction(t,r,D,t,length=3*D)
 z=r.copy();z[6]+=1
 b,_=correction(t,z,D,t,length=3*D)
 np.testing.assert_array_equal(a[:7],b[:7]);assert a[7]!=b[7]
def eval_one(par):
 f,k,pin,h=par
 blob=Path(f);assert sha256(blob.read_bytes()).hexdigest()==pin
 with np.load(blob) as z:
  m=(z["t"]>start(2020)-91*D)&(z["t"]<start(2022))
  t,y,p,c=[z[x][m] for x in ("t","y",k,"prior")]
 assert np.all(np.diff(t)>0) and np.isfinite(p).all() and np.isfinite(c).all()
 ys=y.astype(bool);r=ys-p
 tr=(t>=start(2020)-90*D)&(t<start(2020))
 e=t>=start(2020);te=t[e]; y=ys[e];p=p[e];c=c[e];b=p>c
 f0=r[tr].mean();d,_=correction(t,r,h,te)
 lag,_=correction(t,r,h,te,D)
 pred={"native":p,"frozen":np.clip(p+f0,0,1),"online":np.clip(p+d,0,1),"delay_1d":np.clip(p+lag,0,1)}
 out={}
 for year in (2020,2021):
  a=(te>=start(year))&(te<start(year+1));yy=y[a]; bb=b[a]; err=bb!=yy
  def ba(ok): return float(50*(ok[yy].mean()+ok[~yy].mean()))
  dates=te[a].astype("datetime64[s]").astype("datetime64[M]")
  masks=np.array([dates==k for k in np.unique(dates)])
  rng=np.random.default_rng(20261215);i=rng.integers(len(masks),size=(2000,len(masks)))
  den=masks.sum(1)[i].sum(1)
  loss={};sc={}
  for k,v in pred.items():
   pp=v[a];dx=pp>c[a]; ch=dx!=bb;fix=ch&err
   loss[k]=np.square(pp-yy)
   sc[k]=dict(brier=float(loss[k].mean()),ba_pct=ba(dx==yy),changed=int(ch.sum()),repairs=int(fix.sum()),harms=int((ch&~err).sum()),oracle_repair_only_pct=ba((~err)|fix))
  ci={}
  for k in ("native","frozen","delay_1d"):
   w=masks@(loss[k]-loss["online"])
   ci[k]=np.quantile(w[i].sum(1)/den,[.025,.975]).tolist()
  out[year]=dict(n=int(a.sum()),scores=sc,online_brier_gain_ci=ci)
 return out
if __name__=="__main__":
 test_prefix()
 print(json.dumps({h:eval_one(p) for h,p in PIN.items()},indent=2))
