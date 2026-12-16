from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
p,b=sys.argv[1:]
parent=Path(p).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
s=s.replace('Fm,av=minute_days(t,Path("input"))','Fm,av=hour_features(t,h,y,p,thr)')
assert 'Fm,av=hour_features(t,h,y,p,thr)' in s
s=s[:s.index(" pivot=9*side")]+''' pivot=3*side+Fm[:,0]
 codes={"inertia_only":pivot,"recent_errors":3*pivot+Fm[:,1],"mirror":3*pivot+Fm[:,2],"count":3*pivot+Fm[:,3]}
 pred={"twin":p}
 for k,raw in codes.items():
  pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
  yy=y[sel]; th=thr[sel]; ref=p[sel]>th
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],int)
  I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; d=pp>th; good=d==yy
   ci={}
   for comp in ("twin","mirror"):
    pb=pred[comp][sel]; base=(pb>th)==yy
    diff=good.astype(int)-base.astype(int); loss=(pb-yy)**2-(pp-yy)**2
    bs=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
    ci[comp]=dict(ba=np.quantile(bs,[.025,.975]).tolist(),brier=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
   sc[k]=dict(ba=50.*float(good[yy].mean()+good[~yy].mean()),brier=float(((pp-yy)**2).mean()),repair=int(((d!=ref)&good).sum()),harm=int(((d!=ref)&~good).sum()),ci=ci)
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),order_token_change=int((sel&avail&(Fm[:,1]!=Fm[:,2])).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def hour_features(t,h,y,p,thr):
 direction=p>thr
 keys=t[:,None]-h*np.arange(1,5)
 at=np.minimum(np.searchsorted(t,keys),len(t)-1)
 valid=(t[at]==keys).all(1)&np.isfinite(p[at]).all(1)&np.isfinite(thr[at]).all(1)
 assert h==86400 and (keys[valid]<=t[valid,None]-h).all()
 def streak(x):return np.minimum(2,np.cumprod(x.astype(int),axis=1).sum(1))
 def make(Y):
  e=direction[at]!=Y[at];same=direction[at]==direction[:,None]
  return np.c_[streak(same),streak(e),streak(e[:,::-1]),np.minimum(2,e.sum(1))]
 raw=make(y)
 j=len(y)//2;v=y.copy();v[j:]=~v[j:]
 np.testing.assert_array_equal(raw[:j+1][valid[:j+1]],make(v)[:j+1][valid[:j+1]])
 return raw,valid
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
