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
src=src[:start]+''' pivot=18*side+6*(f[:,0]+1)+2*(f[:,1]+1)+f[:,2]
 codes=dict(no_absorption=pivot,actual=4*pivot+f[:,3],mirror=4*pivot+f[:,4],net_only=4*pivot+f[:,5])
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
  out[year]=dict(changed_by_reverse=int((sel&avail&(f[:,3]!=f[:,4])).sum()),nontrivial=int((sel&avail&((f[:,3]==1)|(f[:,3]==2))).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def labels(d):
 a=d[:,:8];b=d[:,8:];u=a.sum(1);v=b.sum(1)
 k=abs(u); side=np.sign(u)
 def erased(z):
  w=np.maximum(0,-(side[:,None]*z.cumsum(1)).min(1))
  return np.where(k==0,3,np.where(w==0,0,np.where(w<k,1,2)))
 return np.c_[side,np.sign(v),k>2,erased(b),erased(b[:,::-1]),erased(v[:,None])]
def enc(z):
 d=np.diff(z,axis=1)
 return labels(np.where(d>1e-12,1,np.where(d< -1e-12,-1,0)))
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(18,1,-1)
 assert keys.shape[1]==17 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]; z=np.log(bars[:,:,3])
 assert np.isfinite(z[v]).all()
 return enc(z),v.all(1)
d=np.array([[1]+[0]*7+[-1,1]+[0]*6])
a=labels(d);assert a[0,3:6].tolist()==[2,0,0]
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
