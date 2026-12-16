from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 state=3*pivot+Fm[:,1]
 drift,lag,noise,valid_state=context(B,c,a,t,h,tr)
 avail=avail&valid_state
 initial=tr&avail
 elig=initial|(test&avail)
 both=Fm[:,1]>0
 paired=drift!=lag
 codes={"count":state,"drift":2*state+drift,"lagged":2*state+lag,"volatility":2*state+noise}
 pred={"twin":p}
 for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel]
  ref=p[sel]>th; good0=ref==yy
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M))); den=M.sum(1)[i].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; v=pp>th; good=v==yy
   cmp="count" if k in ("drift","lagged","volatility") else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),returned=int((sel&avail&both).sum()),phase_changed=int((sel&avail&paired).sum()),up_regime=int((sel&avail&drift).sum()),vol_regime=int((sel&avail&noise).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(close):
 near=(close>=.999)&(close<=1.001)
 e=np.flatnonzero(near & ~np.r_[True,near[:-1]])
 return (int(np.sign(close[-1]-1)),min(2,len(e)),int(e[-1]//8+1) if len(e) else 0,int(((e+8)%24).max()//8+1) if len(e) else 0)
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0)
 assert B["gather"](c,a,t[:1]-h)[0].shape[1]==48
 out=np.array([encode(r[-24:,3]/r[-24,0]) if v else (0,0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=np.full(24,1.005);a=z.copy();b=z.copy();a[6]=b[14]=1.
assert encode(a)[:2]==encode(b)[:2] and encode(a)[2]!=encode(b)[2]
def context(B,c,a,t,h,tr):
 def calc(offset):
  keys=t[:,None]-h*np.arange(31+offset,offset,-1)
  j,v=B["exact"](c,keys)
  s=np.log(a[j,3]);d=np.diff(s,axis=1)
  assert np.all(keys[:,-1]<=t-h)
  return s[:,-1]>s[:,0],d.std(1),v.all(1)
 drift,v,ok=calc(0);lag,_,ok2=calc(7);valid=ok&ok2
 cut=np.median(v[tr&valid])
 return drift,lag,v>cut,valid
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features,"context":context})
