from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=responses(t,h,p,thr,ok)')
assert 'f,av=responses(t,h,p,thr,ok)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=9*side
 codes=dict(total=pivot+f[:,0],reset=pivot+f[:,1],rotate=pivot+f[:,2])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,1]!=f[:,2])).sum()),nontrivial=int((sel&avail&(f[:,1]!=f[:,0])).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
def sign(x):return np.where(x>1e-10,1,np.where(x< -1e-10,-1,0))
def reset(w):
 z=np.zeros(len(w));last=np.full(len(w),-1);m=np.zeros(len(w),int)
 for j in range(w.shape[1]):
  q=z+w[:,j];m+=1
  fire=(m>=2)&(sign(z)!=0)&((sign(z)*sign(q))<=0)
  last[fire]=j
  z=np.where(fire,0.,q)
  m[fire]=0
 age=np.minimum(2,w.shape[1]-1-last)
 return 3*(sign(z)+1)+age
def norm(values):
 w=sliding_window_view(values,13,axis=1)
 spread=np.maximum(1e-12,np.median(np.abs(w[:,:,:-1]),axis=2))
 return w[:,:,-1]/spread
def responses(t,h,p,thr,ok):
 keys=t[:,None]-h*np.arange(24,0,-1)
 j=np.minimum(np.searchsorted(t,keys),len(t)-1)
 av=((t[j]==keys)&ok[j]&np.isfinite(p[j])&np.isfinite(thr[j])).all(1)
 assert (keys<t[:,None]).all()
 f=norm(p[j]-thr[j])
 return np.c_[3*(sign(f.sum(1))+1)+2,reset(f),reset(np.roll(f,4,axis=1))],av
x=np.array([[1.,-2.,1.],[-2.,1.,1.]])
assert reset(x)[0]!=reset(x)[1] and sign(x.sum(1)).sum()==0
z=np.arange(40.)[None,:]
f=norm(z);z[0,30:]=0
np.testing.assert_equal(f[:,:18],norm(z)[:,:18])
exec(compile(src,"<pinned_H1_parent>","exec"),{"__name__":"__main__","responses":responses})
