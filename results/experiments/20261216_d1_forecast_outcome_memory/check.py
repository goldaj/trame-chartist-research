from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
p,b=sys.argv[1:]
parent=Path(p).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
s=s.replace('Fm,av=minute_days(t,Path("input"))','Fm,av=hour_features(t,h,y,p,thr)')
assert 'Fm,av=hour_features(t,h,y,p,thr)' in s
s=s[:s.index(" pivot=9*side")]+''' pivot=4*side
 codes={"verdict":pivot+Fm[:,0],"direction":pivot+Fm[:,1],"old":pivot+Fm[:,2]}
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
   for comp in ("twin","direction","old"):
    pb=pred[comp][sel]; base=(pb>th)==yy
    diff=good.astype(int)-base.astype(int); loss=(pb-yy)**2-(pp-yy)**2
    bs=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
    ci[comp]=dict(ba=np.quantile(bs,[.025,.975]).tolist(),brier=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
   sc[k]=dict(ba=50.*float(good[yy].mean()+good[~yy].mean()),brier=float(((pp-yy)**2).mean()),repair=int(((d!=ref)&good).sum()),harm=int(((d!=ref)&~good).sum()),ci=ci)
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),token_changes=[int((sel&avail&(Fm[:,0]!=Fm[:,i])).sum()) for i in [1,2]],scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def hour_features(t,h,y,p,thr):
 assert h==86400 and np.all(t%h==0)
 keys=t[:,None]-np.arange(1,5)[None,:]*h
 idx=np.minimum(t.searchsorted(keys),len(t)-1)
 av=(t[idx]==keys).all(1)&np.isfinite(p[idx]).all(1)&np.isfinite(thr[idx]).all(1)
 assert (t[idx[av]]<=t[av,None]-h).all()
 ys=y[idx].astype(int)
 verdict=((p[idx]>thr[idx])==y[idx]).astype(int)
 return np.c_[2*verdict[:,0]+verdict[:,1],2*ys[:,0]+ys[:,1],2*verdict[:,2]+verdict[:,3]],av
n=10
t0=np.arange(n)*86400; y0=np.arange(n)%2==0;p0=np.full(n,.4);th0=np.full(n,.5)
R,V=hour_features(t0,86400,y0,p0,th0)
yy=y0.copy();yy[7:]=~yy[7:]
S,U=hour_features(t0,86400,yy,p0,th0)
np.testing.assert_equal(R[V&(t0<=t0[7])],S[U&(t0<=t0[7])])
assert not np.array_equal(R[8:],S[8:])
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
