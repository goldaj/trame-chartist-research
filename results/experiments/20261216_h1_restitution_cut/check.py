from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=responses(B,c,a,t,h,p,thr,ok)')
assert 'f,av=responses(B,c,a,t,h,p,thr,ok)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=18*side
 codes=dict(recovery=pivot+f[:,0],mirror=pivot+f[:,1],fixed=pivot+f[:,2],rotate=pivot+f[:,3])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,0]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,0]!=f[:,1])).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def flip(v):return np.c_[np.zeros(len(v),bool),v[:,1:]!=v[:,:-1]]
def encode(z,k):
 n,w=z.shape
 j=np.max(np.where(k,np.arange(w),0),axis=1)
 d=z[:,-1]-z[np.arange(n),j]
 age=w-1-j
 a=np.where(age<2,0,np.where(age<4,1,2))
 l=(np.abs(np.diff(z,axis=1))*(np.arange(w-1)[None,:]>=j[:,None])).sum(1)
 sign=np.where(d>1e-12,1,np.where(d< -1e-12,-1,0))
 eff=(np.abs(d)>.5*l+1e-12).astype(int)
 return 6*(sign+1)+2*a+eff
def cuts(z):
 th=2*np.median(np.abs(np.diff(z,axis=1)),axis=1)
 th=np.maximum(th,1e-10)
 hi=z[:,0].copy()
 lo=hi.copy()
 went=np.zeros(len(z),bool)
 result=np.zeros_like(z,bool)
 for j in range(1,z.shape[1]):
  x=z[:,j]
  done=went&(x-np.minimum(lo,x)>=th-1e-12)
  hi=np.where(done,x,np.where(went,hi,np.maximum(hi,x)))
  arm=(~went)&(hi-x>=th-1e-12)
  lo=np.where(arm|done,x,np.where(went,np.minimum(lo,x),lo))
  went=(went|arm)&~done
  result[:,j]=done
 return result
fixture=np.array([[0,1,2,1,0,1,2,3,2,3,4,3,2.],[0,1,2,3,4,5,6,7,8,9,10,11,12.]])
assert list(np.flatnonzero(cuts(fixture)[0]))==[6]
assert not cuts(fixture)[1].any()
np.testing.assert_equal(cuts(fixture),cuts(fixture+np.log(10)))
def responses(B,c,a,t,h,p,thr,ok):
 keys=t[:,None]-h*np.arange(14,1,-1)
 f,v=B["exact"](c,keys)
 assert (keys<t[:,None]-h).all()
 z=np.log(a[f,3])
 hist=cuts(z)
 mirror=cuts(-z)
 fixed=(keys//h)%3==0
 rot=np.roll(hist,4,axis=1);rot[:,0]=False
 valid=v.all(1)&np.isfinite(z).all(1)&ok
 return np.c_[encode(z,hist),encode(z,mirror),encode(z,fixed),encode(z,rot)],valid
exec(compile(src,"<pinned_H1_parent>","exec"),{"__name__":"__main__","responses":responses})
