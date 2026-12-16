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
src=src[:start]+''' pivot=729*side+f[:,1]
 codes=dict(histogram=pivot,mirror_merged=729*side+f[:,2],oriented=2187*side+3*f[:,2]+f[:,3],mirror_local=2187*side+3*f[:,2]+f[:,4])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,3]!=f[:,4])).sum()),nontrivial=int((sel&avail&(f[:,3]!=1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def circle(z):
 rev=z[:,::-1]; w=3**np.arange(5,-1,-1)
 can=np.min(np.stack([np.roll(z,i,axis=1)@w for i in range(6)]),axis=0)
 inv=np.min(np.stack([np.roll(rev,i,axis=1)@w for i in range(6)]),axis=0)
 return np.minimum(can,inv),np.sign(inv-can)+1,np.sort(z,axis=1)@w
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(13,1,-1)
 assert keys.shape[1]==12 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]
 ret=np.log(bars[:,:,3])-np.log(bars[:,:,0])
 assert np.isfinite(ret[v]).all()
 tau=np.median(np.abs(ret[:,:6]),axis=1)[:,None]
 r=ret[:,6:]
 z=np.where(r>tau,2,np.where(r< -tau,0,1))
 klass,ori,bag=circle(z)
 flip=np.random.default_rng(20261216).integers(0,2,size=len(z)).astype(bool)
 return np.c_[np.sign(r.sum(1)).astype(int),bag,klass,ori,np.where(flip,2-ori,ori)],v.all(1)
z=np.array([[int(k) for k in "011202"]])
a,b,c=circle(z);d,e,f=circle(z[:,::-1]);g,h,i=circle(np.roll(z,2,axis=1))
assert a[0]==d[0]==g[0] and b[0]==h[0] and b[0]==2-e[0] and b[0]!=1 and c[0]==f[0]==i[0]
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
