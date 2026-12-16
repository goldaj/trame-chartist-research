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
src=src[:start]+''' pivot=12*side
 codes=dict(union=pivot+f[:,0],sum=pivot+f[:,1],rotate=pivot+f[:,2])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,0]!=f[:,2])).sum()),nontrivial=int((sel&avail&(f[:,0]!=f[:,1])).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
def encode(w):
 n,k=w.shape
 carry=np.zeros(n,int);last=np.full(n,-1)
 for j in range(k):
  q=carry+w[:,j]
  last[q>=3]=j
  carry=q%3
 age=k-1-last
 age=np.select([last<0,age<=1,age<=3],[3,0,1],default=2)
 return 3*age+carry
def pulses(raw):
 w=sliding_window_view(raw,13,axis=1)
 return w[:,:,-1]>np.median(w[:,:,:-1],axis=2)
x=np.array([[1,0,0,0,1,1,0,0,0,0,0,0]],int);y=np.zeros_like(x);y[0,[0,11]]=1
assert encode(x|y)[0]!=encode(x+y)[0]
ra=np.arange(40.)[None,:]
p=pulses(ra)
ra[0,30:]=0
assert np.array_equal(p[:,:18],pulses(ra)[:,:18])
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(25,1,-1)
 j,v=B["exact"](c,keys)
 assert v.shape[1]==24 and (keys<t[:,None]-h).all()
 z=a[j]
 x=pulses(np.log(z[:,:,1]/z[:,:,2])); y=pulses(z[:,:,4])
 assert x.shape[1]==12
 return np.c_[encode(x|y),encode(x.astype(int)+y.astype(int)),encode(x|np.roll(y,4,axis=1))],v.all(1)
exec(compile(src,"<pinned_H1_parent>","exec"),{"__name__":"__main__","responses":responses})
