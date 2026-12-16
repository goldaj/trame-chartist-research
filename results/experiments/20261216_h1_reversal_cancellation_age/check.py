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
 codes=dict(no_age=pivot,lifo=3*pivot+f[:,2],fifo=3*pivot+f[:,3])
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
  out[year]=dict(changed_by_pairing=int((sel&avail&(f[:,2]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,2]!=1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def survivors(x,old):
 ix=[];side=0
 for j,sg in enumerate(x):
  if not sg: continue
  if ix and sg!=side:
   ix.pop(0 if old else -1)
  else:
   ix.append(j);side=sg
 assert len(ix)==abs(x.sum()) and (not ix or side==np.sign(x.sum()))
 return int(np.sign(sum(1 if j<8 else -1 for j in ix)))
def enc(y):
 d=np.diff(y,axis=1)
 s=np.where(d>1e-12,1,np.where(d< -1e-12,-1,0))
 out=[]
 for x in s:
  z=x.sum()
  out.append((int(np.sign(z)),int(abs(z)>2),survivors(x,False)+1,survivors(x,True)+1))
 return np.array(out)
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(18,1,-1)
 assert keys.shape[1]==17 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]; z=np.log(bars[:,:,3])
 assert np.isfinite(z[v]).all()
 return enc(z),v.all(1)
d=np.zeros(16);d[0]=1;d[8]=1;d[15]=-1
z=np.cumsum(np.r_[0,d])[None,:]
assert enc(z).tolist()==[[1,0,2,0]]
np.testing.assert_array_equal(enc(z),enc(z+20))
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
