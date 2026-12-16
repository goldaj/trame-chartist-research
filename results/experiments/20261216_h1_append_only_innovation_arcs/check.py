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
src=src[:start]+''' pivot=9*side+3*(f[:,0]+1)+f[:,1]
 codes=dict(no_order=pivot,arcs=16*pivot+f[:,2],mirror=16*pivot+f[:,3])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,2]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,2]!=0)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def sg(x):return np.where(x>1e-12,1,np.where(x< -1e-12,-1,0))
def innovation(z):
 return sg(z[:,4:]-(z[:,3:-1]+(z[:,3:-1]-z[:,:-4])/3))
def arc(s):
 d=s[:,-1]
 starts=((s!=0)&(s!=np.c_[np.zeros(len(s),int),s[:,:-1]])).sum(1)
 long=(d!=0)&(s[:,-2]==d)&(s[:,-3]==d)
 return np.where(d!=0,4*(d+1)+2*(starts>=2)+long,0)
def enc(z):
 a=innovation(z)
 return np.c_[sg(z[:,-1]-z[:,0]),sg(a.sum(1))+1,arc(a),arc(a[:,::-1])]
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(17,1,-1)
 assert keys.shape[1]==16 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]; z=np.log(bars[:,:,3])
 assert np.isfinite(z[v]).all()
 return enc(z),v.all(1)
z=np.array([[0,1,1,2,1,-1,5,7,9,10,10,9,8,7,6,6]],float)
for k in range(5,16):
 np.testing.assert_array_equal(innovation(z[:,:k]),innovation(z)[:,:k-4])
np.testing.assert_array_equal(enc(z),enc(z+20))
assert enc(z)[0,2]!=enc(z)[0,3]
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
