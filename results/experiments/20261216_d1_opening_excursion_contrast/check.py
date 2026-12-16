from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
p,b=sys.argv[1:]
parent=Path(p).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
s=s.replace('Fm,av=minute_days(t,Path("input"))','Fm,av=hour_features(B,c,a,t,h)')
assert 'Fm,av=hour_features(B,c,a,t,h)' in s
s=s[:s.index(" pivot=9*side")]+''' pivot=9*side+Fm[:,0]
 codes={"net":pivot,"chord":3*pivot+Fm[:,1],"mirror":3*(9*side+3*(Fm[:,0]//3)+Fm[:,2]//3)+Fm[:,2]%3}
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
   for comp in ("twin","net","mirror"):
    pb=pred[comp][sel]; base=(pb>th)==yy
    diff=good.astype(int)-base.astype(int); loss=(pb-yy)**2-(pp-yy)**2
    bs=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
    ci[comp]=dict(ba=np.quantile(bs,[.025,.975]).tolist(),brier=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
   sc[k]=dict(ba=50.*float(good[yy].mean()+good[~yy].mean()),brier=float(((pp-yy)**2).mean()),repair=int(((d!=ref)&good).sum()),harm=int(((d!=ref)&~good).sum()),ci=ci)
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),order_token_change=int((sel&avail&(codes["chord"]!=codes["mirror"])).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def cls(z,b):
 nz=np.flatnonzero(np.abs(z)>b+1e-12)
 if not len(nz):return 0,2
 start=nz[0]; side=1 if z[start]>0 else -1
 visited=np.flatnonzero(side*z[start+1:]<=1e-12)
 if not len(visited):return side,2
 return side,int(visited[0]+1>6)
def encode(prior,today):
 b=.25*np.log(prior[:,1].max()/prior[:,2].min())
 r=np.log(today[:,3]/today[0,0]); inc=np.diff(np.r_[0,r])
 end=int(r[-1]>1e-12)-int(r[-1]<-1e-12)
 sign,delay=cls(r,b)
 other,slow=cls(np.cumsum(np.roll(inc,8)),b)
 return 3*(end+1)+sign+1,delay,9*(other+1)+slow
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(r[:24],r[24:]) if good else (0,0,0) for r,good in zip(rows,ok)])
 ordinary=out.copy()
 # Keep identical state space: base uses aligned sign, rotated feature replaces it.
 ordinary[:,2]=ordinary[:,2]//9*3+ordinary[:,2]%9
 return ordinary,ok
z=np.array([0.,.2,.3,.2,-.01,-.02]);w=np.array([0.,-.02,-.01,.2,.3,.2])
assert cls(z,.15)==(1,0) and cls(w,.15)==(1,2)
assert cls(-z,.15)==(-1,0)
a=np.tile([1.,1.4,.7,1.,1.],(24,1)); a[0,3]=2.;a[-1,3]=.8
assert encode(a,a)==encode(a*317,a*317)
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
