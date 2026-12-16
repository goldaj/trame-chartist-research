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
src=src[:start]+''' pivot=6*side+2*(f[:,0]+1)+f[:,1]
 codes=dict(no_order=pivot,arrival=3*pivot+f[:,2],rotation_center=3*pivot+f[:,3],center=3*pivot+f[:,4],edge=3*pivot+f[:,5])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,4]!=f[:,3])).sum()),changed_by_center=int((sel&avail&(f[:,2]!=f[:,4])).sum()),nontrivial=int((sel&avail&(f[:,2]!=1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
def marks(x):
 x=np.asarray(x,float)
 windows=sliding_window_view(x,25,axis=1)
 threshold=np.sort(windows[:,:,:-1],axis=2)[:,:,17]
 return windows[:,:,-1]>threshold
def lead_raw(v,a):
 return (v[:,:-1]&a[:,1:]).sum(1)-(a[:,:-1]&v[:,1:]).sum(1)
def enc(rows):
 z=np.log(rows[:,:,3])
 rv=np.log(rows[:,:,1]/rows[:,:,2]);vx=rows[:,:,4]
 a,v=marks(rv),marks(vx)
 assert a.shape[1]==12
 edge=a[:,-1].astype(int)-a[:,0].astype(int)
 correction=v.sum(1)*edge
 plain=lead_raw(v,a)
 cent=12*plain-correction
 rot=12*lead_raw(np.roll(v,4,axis=1),a)-correction
 csum=sum(12*lead_raw(np.roll(v,k,axis=1),a)-correction for k in range(12))
 assert (csum==0).all()
 return np.c_[np.sign(z[:,-1]-z[:,-12]).astype(int),((a&v).sum(1)>=2).astype(int),
              np.sign(plain)+1,np.sign(rot)+1,np.sign(cent)+1,edge+1]
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(37,1,-1)
 assert keys.shape[1]==36 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]
 assert np.isfinite(bars[v]).all() and (bars[v][:,:4]>0).all() and (bars[v][:,4]>=0).all()
 return enc(bars),v.all(1)
z=np.r_[[2]*22,[4,5,6,2,7,8,2,3,7,4,1,1,3,2]][None,:]
for k in range(25,36):
 np.testing.assert_array_equal(marks(z[:,:k]),marks(z)[:,:k-24])
np.testing.assert_array_equal(marks(z),marks(z*10))
assert not marks(np.ones((1,36))).any()
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
