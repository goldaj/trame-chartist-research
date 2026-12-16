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
 codes={"net":pivot,"chord":16*pivot+Fm[:,1],"mirror":16*pivot+Fm[:,2]}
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
def parse(x):
 u=np.where(np.abs(x)>1e-12,np.sign(x),0).astype(int)
 runs=[]
 for i,a in enumerate(u):
  if a==0: continue
  if i and u[i-1]==a:
   k,n=runs.pop(); runs.append((k,n+1))
  else:
   runs.append((a,1))
 if not runs:return 0
 side,length=runs[-1]
 return 4*(side+1)+2*(len(runs)>=2)+(length>=6)
def encode(logs):
 dt=logs[-1]-logs[0]
 x=logs-np.linspace(logs[0],logs[-1],len(logs))
 r=x[1:-1]
 return int(dt>1e-12)-int(dt< -1e-12),parse(r),parse(r[::-1])
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(np.log(np.r_[r[-24,0],r[-24:,3]])) if good else (0,0,0) for r,good in zip(rows,ok)])
 return out,ok
z=np.array([0.,-2.,-1.,0.,1.,0.]);z0,z1,z2=encode(z)
assert z0==0 and z1!=z2
_,bb,cc=encode(z+40+np.arange(len(z))*.1)
assert (z1,z2)==(bb,cc)
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
