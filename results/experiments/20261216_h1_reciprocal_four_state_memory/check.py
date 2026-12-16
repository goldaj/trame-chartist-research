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
src=src[:start]+''' pivot=48*side
 codes=dict(reciprocal=pivot+f[:,0],last=pivot+f[:,1],fixed=pivot+f[:,2])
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
  pa=pred["reciprocal"][sel]; pb=pred["last"][sel]
  d=((pa>th)==yy).astype(int)-((pb>th)==yy).astype(int)
  paired_ci=np.quantile(50*(dd(M@(d*yy))/dd(M@yy)+dd(M@(d*~yy))/dd(M@~yy)),[.025,.975]).tolist()
  out[year]=dict(paired_ci=paired_ci,changed_by_rotation=int((sel&avail&(f[:,0]!=f[:,1])).sum()),boundaries_differ=int((sel&avail&(f[:,3]>0)).sum()),nontrivial=int((sel&avail&(f[:,0]!=f[:,2])).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
def encode(w,method,phase=None,trace=False):
 m=np.zeros(len(w),int);last=np.full(len(w),-1);fr=1<<w[:,0];cuts=[]
 for j in range(1,w.shape[1]):
  a=w[:,j-1];b=w[:,j];direct=1<<(4*a+b);opposite=1<<(4*b+a)
  if method=="fixed":fire=(j+phase)%3==0
  else:fire=(a!=b)&((m&(opposite))!=0)
  m=np.where(fire,0,np.where(a!=b,direct if method=="last" else m|direct,m))
  fr=np.where(fire,1<<b,fr|(1<<b));last=np.where(fire,j,last)
  cuts.append(fire)
 if trace:return np.array(cuts,dtype=bool).reshape((-1,len(w)))
 d=(fr&1)+((fr>>1)&1)+((fr>>2)&1)+((fr>>3)&1)-1
 age=np.where(last<0,2,np.minimum(2,w.shape[1]-1-last))
 return 12*w[:,-1]+3*d+age
w=np.array([[0,1,2,3,1,0]])
tr=encode(w,"reciprocal",trace=True)
assert tr[-1,0] and not encode(w,"last",trace=True)[-1,0]
np.testing.assert_equal(tr,encode((w+1)%4,"reciprocal",trace=True))
for i in range(1,7):np.testing.assert_equal(tr[:i-1],encode(w[:,:i],"reciprocal",trace=True))
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(25,1,-1)
 j,v=B["exact"](c,keys)
 assert v.shape[1]==24 and (keys<t[:,None]-h).all()
 z=a[j];r=np.log(z[:,:,3]/z[:,:,0]);u=sliding_window_view(r,13,axis=1)
 th=.5*np.median(np.abs(u[:,:,:-1]),axis=2)
 w=np.where(u[:,:,-1]>th,3,np.where(u[:,:,-1]<-th,0,np.where(u[:,:,-1]<0,1,2)))
 phase=(keys[:,12]//h)%3
 return np.c_[encode(w,"reciprocal"),encode(w,"last"),encode(w,"fixed",phase),(encode(w,"reciprocal",trace=True)!=encode(w,"last",trace=True)).sum(0)],v.all(1)
exec(compile(src,"<pinned_H1_parent>","exec"),{"__name__":"__main__","responses":responses})
