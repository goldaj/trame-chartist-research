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
 codes={"side_only":side,"ratio":3*side+Fm[:,0],"oi":3*side+Fm[:,1],"joint":9*side+3*Fm[:,0]+Fm[:,1],"mirror":9*side+Fm[:,2],"joint_old_mask":9*side+3*Fm[:,0]+Fm[:,1],"ratio_old_mask":3*side+Fm[:,0]}
 pred={"twin":p}
 for k,raw in codes.items():
  
  f=(Fm[:,3]>0) if k.endswith("_old_mask") else np.ones(len(t),bool)
  pred[k]=replay(t,h,p,side,raw,y-p,elig&f,avail&f,test,"online")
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
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),old_mask=int((sel&avail&(Fm[:,3]>0)).sum()),order_token_change=int((sel&avail&(3*Fm[:,0]+Fm[:,1]!=Fm[:,2])).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def hour_features(B,c,a,t,h):
 from hashlib import sha256
 from csv import DictReader
 raw=Path("world_cfe_vx_volume/cfe_cross_2017_2021.csv").read_bytes()
 assert sha256(raw).hexdigest()=="b6fef2f6bd8a2bf31b311b8bb1dffadb69d62dff0568b203992ed704c7dacb35"
 D=lambda k:np.datetime64(k,"D").astype("int64")
 rows=list(DictReader(raw.decode().splitlines()))
 ds=np.array([D(row["date"]) for row in rows]); assert ds[-1]<D("2022-01-01")
 j=np.array([[[int(row[k+"_"+z]) if row[k+"_"+z] else -1 for z in ("volume","oi")]
              for k in ("credit_HY","credit_IG")] for row in rows],dtype="int64")
 origin=t//h-1
 release=ds[1:]+1
 q=np.searchsorted(release,origin,side="right")-1
 ix=np.maximum(q,2)
 dates=ix[:,None]-np.arange(3)
 z=j[dates]
 vol=z[:,:,:,0];oi=z[:,:,:,1]
 ok=(q>=2)&(origin-ds[ix]<=7)&(vol[:,:,0]>=0).all(1)&(oi[:,:,0]>0).all(1)
 both=ok&(vol[:,:,1]>=0).all(1)&(oi[:,:,1]>0).all(1)
 assert (release[ix[ok]]<=origin[ok]).all()
 s=np.sign(vol[:,:2]*oi[:,1:]-vol[:,1:]*oi[:,:2])+1
 g=np.sign(oi[:,:2,0]-oi[:,1:3,0])+1
 out=np.c_[s[:,0,0],g[:,0],3*s[:,1,0]+g[:,1],both]
 return out,ok
sys.argv=[p,b]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
