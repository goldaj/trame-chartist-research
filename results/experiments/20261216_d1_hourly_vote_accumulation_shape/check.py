from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
p,b=sys.argv[1:]
parent=Path(p).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
s=s.replace('Fm,av=minute_days(t,Path("input"))','Fm,av=hour_features(B,c,a,t,h)')
assert 'Fm,av=hour_features(B,c,a,t,h)' in s
s=s[:s.index(" pivot=9*side")]+''' pivot=3*side+Fm[:,0]+1
 codes={"net":pivot,"margin":3*pivot+Fm[:,1],"mirror":3*pivot+Fm[:,2],"votes":9*side+3*Fm[:,3]+Fm[:,4]}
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
def hour_features(B,c,a,t,h):
 from hashlib import sha256
 f=Path("exotic54/private_predictions.npz")
 assert sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
 with np.load(f) as z:
  m=(z["t"]>=1483228800)&(z["t"]<np.datetime64("2022-01-01","s").astype("int64"))
  times=z["t"][m];delta=z["cut"][m]-z["prior"][m]
 assert (np.diff(times)>0).all() and (times%3600==0).all()
 keys=(t-h)[:,None]-np.arange(24,0,-1)*3600
 idx=np.minimum(np.searchsorted(times,keys),len(times)-1)
 valid=(times[idx]==keys).all(1)&np.isfinite(delta[idx]).all(1)
 assert h==86400 and (keys[valid]<(t-h)[valid,None]).all()
 def sign(x):return np.where(x>1e-12,1,np.where(x< -1e-12,-1,0))
 def code(z):return sign(z[:,12:].sum(1)-z[:,:12].sum(1))+1
 d=delta[idx];r=np.roll(d,8,axis=1);v=sign(d)
 np.testing.assert_allclose(d.sum(1),r.sum(1),atol=1e-12)
 return np.c_[sign(d.sum(1)),code(d),code(r),sign(v.sum(1))+1,code(v)],valid
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
