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
 codes=dict(side_only=pivot,hy=3*pivot+f[:,0],vx=3*pivot+f[:,1],contrast=3*pivot+f[:,2],delayed=3*pivot+f[:,3],calendar=2*pivot+f[:,4])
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
  out[year]=dict(changed_by_delay=int((sel&avail&(f[:,2]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,2]!=1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from hashlib import sha256
from csv import DictReader
def responses(B,c,a,t,h):
 raw=Path("world_cfe_vx_volume/cfe_cross_2017_2021.csv").read_bytes()
 assert sha256(raw).hexdigest()=="b6fef2f6bd8a2bf31b311b8bb1dffadb69d62dff0568b203992ed704c7dacb35"
 D=lambda k:np.datetime64(k,"D").astype("int64")
 rows=list(DictReader(raw.decode().splitlines()))
 ds=np.array([D(row["date"]) for row in rows]); assert ds[-1]<D("2022-01-01")
 z=np.array([[[int(row[k+"_"+w]) if row[k+"_"+w] else -1 for w in ("volume","oi")]
              for k in ("credit_HY","VX")] for row in rows],dtype="int64")
 origin=(t-h)//86400
 release=ds[1:]+1
 q=np.searchsorted(release,origin,side="right")-1
 j=np.maximum(q,3)
 vals=z[j[:,None]-np.arange(4)]
 vol=vals[:,:,:,0];oi=vals[:,:,:,1]
 ok=(q>=3)&(origin-ds[j]<=7)&(vol>=0).all((1,2))&(oi>0).all((1,2))
 assert (release[j[ok]]<=origin[ok]).all()
 x=np.sign(vol[:,:2]*oi[:,1:3]-vol[:,1:3]*oi[:,:2])
 return np.c_[x[:,0,0]+1,x[:,0,1]+1,np.sign(x[:,0,0]-x[:,0,1])+1,np.sign(x[:,1,0]-x[:,1,1])+1,(origin-ds[j]>3).astype(int)],ok
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
