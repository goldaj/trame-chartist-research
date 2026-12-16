from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
i0=src.index("   emit=lambda step:")
i1=src.index("\n  with gzip.open",i0)
src=src[:i0]+'''   vol=np.array([p[2] for p in a])
   assert np.isfinite(vol).all() and (vol>=0).all()
   if vol[:30].sum()>0: out[since+3600]=tuple(bridge(x,vol))'''+src[i1:]
src=src.replace("(0,)*6","(0,)*4")
src=src.replace('a.append((float(row[1]),float(row[4])))','a.append((float(row[1]),float(row[4]),float(row[5])))')
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=3*side+(f[:,0]+1)
 codes=dict(net=pivot,frozen_weighted=6*pivot+f[:,1],frozen_uniform=6*pivot+f[:,2],weight_mirror=6*pivot+f[:,3])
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
  out[year]=dict(changed_by_weight_mirror=int((sel&avail&(f[:,1]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,1]/2!=1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def center(x,w):
 q=x-x[0]
 mu=float(np.dot(q[1:31],w)/w.sum())
 q=q[31:]-mu
 r=np.where(q>1e-12,1,np.where(q< -1e-12,-1,0))
 z=r[r!=0]; flips=np.count_nonzero(z[1:]!=z[:-1])
 return 2*(int(r[-1])+1)+int(flips>=3)
def bridge(x,vol):
 assert np.isfinite(x).all() and (x>0).all()
 p=np.log(x);v=vol[:30]
 return int(np.sign(p[-1]-p[0])),center(p,v),center(p,np.ones(30)),center(p,v[::-1])
z=np.exp(np.r_[0,[0]*20,[1]*10,[.1]*30]);w=np.r_[[100]*20,[1]*40]
a=bridge(z,w)
assert a[1]!=a[2] and bridge(10*z,3*w)==a
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","bridge":bridge})
