from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=known(t,h,y,side,ok)')
assert 'f,av=known(t,h,y,side,ok)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=21*side+7*(f[:,0]>0)+f[:,1]
 codes=dict(margins=pivot,agreement=3*pivot+f[:,2],rotated_order=3*pivot+f[:,3])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,2]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,2]!=1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(e):
 last=e[:,0].astype(int)
 def band(a):
  n=(a==a[:,:1]).cumprod(1).sum(1)
  return np.where(n<2,0,np.where(n<4,1,2))
 return np.c_[2*last-1,e.sum(1),band(e),band(np.roll(e,2,axis=1))]
e=np.array([[1,1,1,0,0,0],[1,0,1,0,1,0]],int)
f=encode(e)
assert (f[0,:2]==f[1,:2]).all() and f[0,2]!=f[1,2]
def known(t,h,y,side,ok):
 keys=t[:,None]-h*np.arange(1,7)
 j=np.minimum(t.searchsorted(keys),len(t)-1)
 assert (keys<t[:,None]).all()
 exact=(t[j]==keys)&ok[j]
 return encode(side[j]!=y[j]),exact.all(1)
t=np.arange(20)*3600; y=t%7200==0; s=np.zeros(20,int)
f,_=known(t,3600,y,s,np.ones(20,bool))
y[12:]=~y[12:]
q,_=known(t,3600,y,s,np.ones(20,bool))
np.testing.assert_equal(f[:13],q[:13])
exec(compile(src,"<pinned_H1_parent>","exec"),{"__name__":"__main__","known":known})
