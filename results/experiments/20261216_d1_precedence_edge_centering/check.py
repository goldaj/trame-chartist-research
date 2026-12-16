from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
p,b=sys.argv[1:]
parent=Path(p).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=parent.decode()
s=s.replace('Fm,av=minute_days(t,Path("input"))','Fm,av=hour_features(B,c,a,t,h)')
assert 'Fm,av=hour_features(B,c,a,t,h)' in s
s=s[:s.index(" pivot=9*side")]+''' pivot=6*side+2*(Fm[:,0]+1)+Fm[:,1]
 codes={"same_hour":pivot,"precedence":3*pivot+Fm[:,2]+1,"mirror":3*pivot+Fm[:,3]+1,"centered":3*pivot+Fm[:,4]+1,"edge":3*pivot+Fm[:,5]+1}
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
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),order_token_change=int((sel&avail&(Fm[:,4]!=Fm[:,3])).sum()),changed_by_center=int((sel&avail&(Fm[:,2]!=Fm[:,4])).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def upper(a):
 z=np.sort(a)[-7]
 return a>z
def lead_raw(v,a):
 return int((v[:-1]&a[1:]).sum())-int((a[:-1]&v[1:]).sum())
def lead(v,a):
 return int(np.sign(lead_raw(v,a)))
def encode(r):
 v=upper(r[:,4]);a=upper(np.log(r[:,1]/r[:,2]))
 edge=int(a[-1])-int(a[0])
 correction=int(v.sum())*edge
 ds=[lead_raw(np.roll(v,k),a) for k in range(24)]
 assert sum(24*d-correction for d in ds)==0
 return int(np.sign(np.log(r[-1,3]/r[0,0]))),int((v&a).sum()>=2),int(np.sign(ds[0])),int(np.sign(24*ds[8]-correction)),int(np.sign(24*ds[0]-correction)),edge
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1]==48
 out=np.array([encode(r[-24:]) if good else (0,0,0,0,0,0) for r,good in zip(rows,ok)])
 return out,ok
z=np.zeros(24,bool);w=np.zeros(24,bool);z[[1,8,14]]=True;w[[2,9,15]]=True
assert lead(z,w)==1 and lead(w,z)==-1 and lead(np.roll(z,8),w)!=1
assert not upper(np.ones(24)).any()
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
