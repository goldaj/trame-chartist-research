from pathlib import Path
from hashlib import sha256
import json,numpy as np
from datetime import datetime,timezone
H=3600;D=24*H
PIN="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
def ep(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def counter(t,r,label_cell,valid,forecast_t,use_cell,pseudo,boundary=None):
 o=forecast_t-H if boundary is None else np.repeat(boundary,len(forecast_t))
 lo=np.searchsorted(t,o-90*D,side="right");hi=np.searchsorted(t,o,side="right")
 assert np.all(t[hi[hi>0]-1]<=o[hi>0])
 ans=np.zeros(len(o))
 for k in np.unique(use_cell):
  inc=valid&(label_cell==k)
  cs=np.r_[0,np.cumsum(r*inc)];nn=np.r_[0,np.cumsum(inc)]
  sel=use_cell==k;ii=hi[sel];jj=lo[sel];n=nn[ii]-nn[jj]+pseudo
  ans[sel]=np.divide(cs[ii]-cs[jj],n,out=np.zeros(len(n)),where=n>0)
 return ans
def test():
 t=np.arange(1,11)*H; label=np.arange(len(t))%2;valid=np.ones(len(t),bool)
 r=np.arange(10.)/10;v=r.copy();v[4]+=.2
 a=counter(t,r,label,valid,t,label,96);b=counter(t,v,label,valid,t,label,96)
 np.testing.assert_array_equal(a[:5],b[:5]);assert np.any(a[5:]!=b[5:])
def main():
 test();f=Path("exotic54/private_predictions.npz")
 assert sha256(f.read_bytes()).hexdigest()==PIN
 with np.load(f) as z:
  m=(z["t"]>=ep(2019))&(z["t"]<ep(2022))
  t,y,p,c=[z[k][m] for k in ("t","y","cut","prior")]
 assert np.all(np.diff(t)>0)
 assert np.isfinite(p).all() and np.isfinite(c).all()
 tr=t<ep(2020);e=~tr; y=y.astype(bool);r=y-p
 margin=np.abs(p-c)
 bound=np.quantile(margin[tr],[1/3,2/3])
 assert 0<bound[0]<bound[1]
 a=(p>c).astype(int)*3+np.searchsorted(bound,margin,side="right")
 nxt=np.r_[t[1:],0]
 valid=nxt==t+H
 # A receipt is assigned to the next context only when that next origin is exact.
 now=np.r_[a[1:],-1]
 assert np.all(t[e]-H<t[e])
 Q={}
 for k,lc,fc,pseudo,lim in (
  ("cut",a,a,0,None),("global",a*0,a*0,0,None),
  ("sealed_frozen",a,a,96,ep(2020)-1),("sealed_online",a,a,96,None),("receipt_context",now,a,96,None)):
  d=counter(t,r,lc,valid,t[e],fc[e],pseudo,lim) if k!="cut" else np.zeros(sum(e))
  Q[k]=np.clip(p[e]+d,0,1)
 re={}
 for yr in (2020,2021):
  sel=(t[e]>=ep(yr))&(t[e]<ep(yr+1))
  yy=y[e][sel];th=c[e][sel];bb=Q["cut"][sel]>th
  dates=t[e][sel].astype("datetime64[s]").astype("datetime64[M]")
  mask=np.array([dates==x for x in np.unique(dates)])
  k=np.random.default_rng(20261215).integers(len(mask),size=(2000,len(mask)))
  den=mask.sum(1)[k].sum(1)
  losses={}; stats={}
  for n,b in Q.items():
   h=b[sel]; decision=h>th;correct=decision==yy; ch=decision!=bb
   losses[n]=np.square(h-yy)
   stats[n]=dict(n=len(yy),ba_pct=50*float(correct[yy].mean()+correct[~yy].mean()),brier=float(losses[n].mean()),changed=int(ch.sum()),repairs=int((ch&correct).sum()),harms=int((ch&~correct).sum()))
  gain={n:np.quantile((mask@(losses[n]-losses["sealed_online"]))[k].sum(1)/den,[.025,.975]).tolist() for n in ("cut","receipt_context","sealed_frozen","global")}
  vv=valid&(t>=ep(yr))&(t<ep(yr+1))
  re[yr]=dict(scores=stats,gain_ci=gain,receipts=int(vv.sum()),wrong_cell_if_current=int((vv&(a!=now)).sum()))
 print(json.dumps({"thresholds":bound.tolist(),"years":re},indent=2))
if __name__=="__main__":main()
