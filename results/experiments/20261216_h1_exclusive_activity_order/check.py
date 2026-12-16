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
src=src[:start]+''' pivot=12*side+4*(f[:,0]+1)+f[:,1]
 codes=dict(overlap=pivot,first_exclusive=3*pivot+f[:,2],rotated_order=3*pivot+f[:,3])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,2]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,1]<3)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def enc(pm,vm):
 def first(p,v):
  a=p&~v; b=v&~p
  return np.where(a.any(1)&b.any(1),np.where(a.argmax(1)<b.argmax(1),1,2),0)
 return (pm&vm).sum(1),first(pm,vm),first(np.roll(pm,4,axis=1),np.roll(vm,4,axis=1))
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(13,1,-1)
 assert keys.shape[1]==12 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]
 ret=np.log(bars[:,:,3])-np.log(bars[:,:,0])
 vol=bars[:,:,4]
 assert np.isfinite(ret[v]).all() and np.isfinite(vol[v]).all()
 pm=np.zeros(ret.shape,bool); vm=pm.copy(); rows=np.arange(len(ret))[:,None]
 pm[rows,np.argsort(-np.abs(ret),kind="stable",axis=1)[:,:3]]=True
 vm[rows,np.argsort(-vol,kind="stable",axis=1)[:,:3]]=True
 n,c,d=enc(pm,vm)
 return np.c_[np.sign(ret.sum(1)).astype(int),n,c,d],v.all(1)
p=np.array([[1,0,1,1,0],[0,1,1,1,0]],dtype=bool)
v=np.array([[0,1,1,1,0],[1,0,1,1,0]],dtype=bool)
n,l,r=enc(p,v);assert np.all(n==2) and l.tolist()==[1,2] and r.tolist()==[2,1]
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
