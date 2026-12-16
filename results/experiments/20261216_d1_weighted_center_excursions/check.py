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
 codes={"net":pivot,"weighted":6*pivot+Fm[:,1],"unweighted":6*pivot+Fm[:,2],"mirror":6*pivot+Fm[:,3]}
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
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),order_token_change=int((sel&avail&(Fm[:,1]!=Fm[:,3])).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def center(x,w):
 q=x-x[0];mu=float(np.dot(q,w)/w.sum())
 res=q-mu; signs=np.where(res>1e-12,1,np.where(res< -1e-12,-1,0))
 z=signs[signs!=0]; flips=np.count_nonzero(z[1:]!=z[:-1])
 return 2*(int(signs[-1])+1)+int(flips>=3)
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.zeros((len(t),4),int)
 r=rows[:,-24:]
 ok=ok&np.isfinite(r).all((1,2))&(r[:,:,[0,3]]>0).all((1,2))&(r[:,:,4]>=0).all(1)&(r[:,:,4].sum(1)>0)
 for j in np.flatnonzero(ok):
  x=np.log(r[j,:,3]);w=r[j,:,4]
  out[j]=int(np.sign(x[-1]-np.log(r[j,0,0]))),center(x,w),center(x,np.ones(24)),center(x,np.roll(w,8))
 return out,ok
z=np.r_[[0]*20,1,1,1,.1];v=np.r_[[100]*20,1,1,1,1]
assert center(z,v)!=center(z,np.ones(24))
assert center(z,v)==center(z+5,v*2)
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
