from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=responses(B,c,a,t,h)')
assert 'f,av=responses(B,c,a,t,h)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=side
 codes=dict(side_only=pivot,volume=2*pivot+f[:,0],open_interest=2*pivot+f[:,1],joint=4*pivot+f[:,2],delayed=4*pivot+f[:,3],calendar=2*pivot+f[:,4])
 pred={"cut":p}
 for name,raw in codes.items():pred[name]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel]
  ref=p[sel]>th; good0=ref==yy
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M))); den=M.sum(1)[i].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; v=pp>th; good=v==yy; diff=good.astype(int)-good0.astype(int); loss=(p[sel]-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(changed_by_delay=int((sel&avail&(f[:,2]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,2]==3)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from hashlib import sha256
from csv import reader
def responses(B,c,a,t,h):
 path=Path("world_cfe_vx_volume/cfe_vx_2017_2021.csv")
 raw=path.read_bytes()
 assert sha256(raw).hexdigest()=="54484e830a7f7cd318ca7efb2bc5347953914a6727dda2f8ad3a23343c412e7e"
 rows=list(reader(raw.decode().splitlines()))
 ds=np.array([r[0] for r in rows],dtype="datetime64[D]").astype("int64")
 a=np.array([r[1:] for r in rows],dtype="int64")
 assert len(ds)==1260 and (a>0).all() and (np.diff(ds)>0).all()
 assert ds.max()<np.datetime64("2022-01-01","D").astype("int64")
 origin=(t-h)//86400
 release=ds[1:]+1
 q=np.searchsorted(release,origin,side="right")-1
 j=np.maximum(q,3)
 fresh=(q>=3)&(origin-ds[j]<=7)
 assert np.all(release[j[fresh]]<=origin[fresh])
 def side(j):
  u=(a[j,0]>a[j-1,0]).astype(int)
  o=(a[j,1]<a[j-1,1]).astype(int)
  return u,o,2*u+o
 u,o,flag=side(j)
 stale=side(j-1)[2]
 return np.c_[u,o,flag,stale,(origin-ds[j]>3).astype(int)],fresh
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
