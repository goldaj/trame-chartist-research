from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 native_stable=Fm[:,3]>0
 witnessed_stable=Fm[:,4]>0
 paired=native_stable!=witnessed_stable
 codes={"displacement":pivot,"pressure":3*pivot+Fm[:,1]+1,"rotated":3*pivot+Fm[:,2]+1}
 pred={"twin":p}
 for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 pred["gate"]=np.where(native_stable,pred["pressure"],pred["displacement"])
 pred["witness_gate"]=np.where(witnessed_stable,pred["pressure"],pred["displacement"])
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
   cmp="pressure" if k in ("gate","witness_gate") else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  q=pred["pressure"][sel]
  d0=((q>th)==yy).astype(int)-good0.astype(int)
  b0=50*(dd(M@(d0*yy))/dd(M@yy)+dd(M@(d0*~yy))/dd(M@~yy))
  out[year]=dict(pressure_vs_twin_CI=np.quantile(b0,[.025,.975]).tolist(),n=int(sel.sum()),active=int((sel&avail).sum()),phase_changed=int((sel&avail&paired).sum()),native_fragile=int((sel&avail&~native_stable).sum()),witness_fragile=int((sel&avail&~witnessed_stable).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def pressure(d):
 u=np.r_[0.,d.cumsum()]
 up=(u-np.minimum.accumulate(u)).max()
 down=(np.maximum.accumulate(u)-u).max()
 return int(up-down>1e-12)-int(down-up>1e-12)
def stable(d):
 k=pressure(d)
 if len(d)<2:return True
 for i in range(len(d)-1):
  x=np.r_[d[:i],d[i]+d[i+1],d[i+2:]]
  if pressure(x)!=k:return False
 return True
def encode(close):
 d=np.diff(np.r_[0.,np.log(close)])
 rot=np.roll(d,-8)
 np.testing.assert_allclose(d.sum(),rot.sum(),atol=1e-12)
 return int(np.sign(np.log(close[-1]))),pressure(d),pressure(rot),int(stable(d)),int(stable(rot))
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0)
 assert B["gather"](c,a,t[:1]-h)[0].shape[1]==48
 out=np.array([encode(r[-24:,3]/r[-24,0]) if v else (0,0,0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=np.zeros(24);z[[0,8,16]]=[3,-4,2]
assert pressure(z)==-1 and pressure(np.roll(z,-8))==1
assert not stable(np.array([2.,-3.,2.])) and stable(np.array([1.,1.,1.]))
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})