from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
p,b=sys.argv[1:]
parent=Path(p).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
s=s.replace('Fm,av=minute_days(t,Path("input"))','Fm,av=hour_features(B,c,a,t,h)')
assert 'Fm,av=hour_features(B,c,a,t,h)' in s
s=s[:s.index(" pivot=9*side")]+''' pivot=27*side
 codes={"recoup":pivot+Fm[:,0],"mirror":pivot+Fm[:,1],"fixed":pivot+Fm[:,2]}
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
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),order_token_change=int((sel&avail&(Fm[:,0]!=Fm[:,1])).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def closed(path,b):
 Hi=Lo=path[0];pending=False;found=[]
 for j,z in enumerate(path[1:],1):
  if not pending:
   Hi=max(Hi,z)
   if Hi-z>=b:
    pending=True;Lo=z
  else:
   Lo=min(z,Lo)
   if z-Lo>=b:
    found.append(j);Hi=z;pending=False
 return found
def token(path,ends):
 k=ends[-1] if ends else 0
 age=len(path)-1-k
 ag=0 if age<4 else 1 if age<12 else 2
 d=np.sign(np.round(path[-1]-path[k],12))
 return int(9*min(2,len(ends))+3*(d+1)+ag)
def encode(prior,today):
 b=max(1e-12,.25*np.log(prior[:,1].max()/prior[:,2].min()))
 r=np.log(np.r_[today[0,0],today[:,3]])
 return token(r,closed(r,b)),token(r,closed(-r,b)),token(r,[4,12,20])
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(r[:24],r[24:]) if good else (0,0,0) for r,good in zip(rows,ok)])
 return out,ok
z=np.array([0,3,2,1,2,3,1,2,3.])
assert closed(z,2)[0]==5 and closed(-z,2)[0]==3
assert closed(z+75,2)==closed(z,2)
assert closed(z[:6],2)==[i for i in closed(z,2) if i<6]
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
