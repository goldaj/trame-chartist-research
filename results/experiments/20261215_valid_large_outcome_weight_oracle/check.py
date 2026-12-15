from pathlib import Path
from hashlib import sha1
import numpy as np
import sys,json
def analyze(t,y,p,thr,pred,v,initial,big,ep):
 q=pred["large"]>thr;base=p>thr;bands=np.abs(p-thr)>np.median(np.abs(p[initial]-thr[initial]))
 old=(pred["equal"]>thr)!=base
 old|=(pred["small"]>thr)!=base
 old|=(pred["frozen_large"]>thr)!=base
 cflip=q!=base
 new=cflip&~old
 assert np.all(~cflip|v)
 output={}
 for yr in (2020,2021):
  sel=(t>=ep(f"{yr}-01-01"))&(t<ep(f"{yr+1}-01-01"))
  yy=y[sel];w=np.where(yy,50./yy.sum(),50./(~yy).sum())
  err=base[sel]!=yy;f0=old[sel];fl=new[sel]
  dates=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  rand=np.zeros(4096);rng=np.random.default_rng(20261215)
  for t0 in np.unique(dates):
   for j in (0,1):
    for k in (0,1):
     mask=(dates==t0)&(bands[sel]==j)&(base[sel]==k)&v[sel]&~f0
     n=int(mask.sum());b=int((mask&err).sum());x=int((mask&fl).sum())
     if x:rand+=rng.hypergeometric(b,n-b,x,size=len(rand))*(50./(~yy).sum() if k else 50./yy.sum())
  gain=float(w[fl&err].sum()); base_oracle=float(w[(~err)|f0].sum())
  tail=(1+np.sum(rand>=gain-1e-10))/(1+len(rand))
  observed={}
  for n,m in (("after_large",big[sel]),("after_small",~big[sel])):
   hits={"native":~err,"large":q[sel]==yy,"equal":(pred["equal"][sel]>thr[sel])==yy}
   observed[n]={"n":int(m.sum()),"ba_pct":{l:50*float(h[m&yy].mean()+h[m&~yy].mean()) for l,h in hits.items()}}
  output[yr]={"n":int(sel.sum()),"witness_ceiling_pct":base_oracle,"candidate_ceiling_pct":base_oracle+gain,"gain_pp":gain,"unique_repairs":int((fl&err).sum()),"unique_flips":int(fl.sum()),"placebo_p95_pp":float(np.quantile(rand,.95)),"tail":tail,"adjusted_tail":float(min(1.,2*tail)),"strata_after_outcome":observed}
 print(json.dumps(output,indent=2))
if __name__=="__main__":
 r=Path(sys.argv.pop(1)).read_bytes()
 assert sha1(f"blob {len(r)}\0".encode()+r).hexdigest()=="e4ca3cb400ac8585193fff8afe9e5c64049cef90"
 text=r.decode("utf-8")
 assert text.count(" out={}")==1
 text=text.replace(" out={}"," return analyze(t,y,p,thr,pred,v,initial,big,ep)\n out={}")
 exec(compile(text,"<pinned_parent>","exec"),{"__name__":"__main__","analyze":analyze})
