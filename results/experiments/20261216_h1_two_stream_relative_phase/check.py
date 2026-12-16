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
src=src[:start]+''' codes=dict(histogram=49*side+f[:,0],independent=4096*side+f[:,1],joint=4096*side+f[:,2],phase_witness=4096*side+f[:,3])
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,2]!=f[:,3])).sum()),nontrivial=int((sel&avail&(f[:,4]>1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def canonical(a):
 w=2**np.arange(5,-1,-1)
 return np.min(np.stack([np.roll(a,k,axis=1)@w for k in range(6)]),axis=0)
def joint(a,b):
 w=4**np.arange(5,-1,-1)
 return np.min(np.stack([np.roll(2*a+b,k,axis=1)@w for k in range(6)]),axis=0)
def period(a):
 p=np.full(len(a),6,dtype=int)
 for k in (3,2,1):p[(a==np.roll(a,k,axis=1)).all(1)]=k
 return p
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(13,1,-1)
 assert keys.shape[1]==12 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]; logs=np.log(bars[:,:,3])-np.log(bars[:,:,0]); vol=bars[:,:,4]
 assert np.isfinite(logs[v]).all() and np.isfinite(vol[v]).all()
 p=(logs[:,6:]>0).astype(int);q=(vol[:,6:]>np.median(vol[:,:6],axis=1)[:,None]).astype(int)
 shifts=np.random.default_rng(20261216).integers(0,6,len(q)); w=q[np.arange(len(q))[:,None],(np.arange(6)[None,:]+shifts[:,None])%6]
 raw=joint(p,q); fake=joint(p,w);g=np.gcd(period(p),period(q))
 assert np.array_equal(canonical(q),canonical(w)) and np.all(raw[g==1]==fake[g==1])
 return np.c_[7*p.sum(1)+q.sum(1),64*canonical(p)+canonical(q),raw,fake,g],v.all(1)
p=np.array([[0,0,1,0,0,1]]);q=np.array([[0,1,0,0,1,0]]);r=np.array([[1,0,0,1,0,0]])
assert canonical(q)[0]==canonical(r)[0] and joint(p,q)[0]!=joint(p,r)[0]
assert joint(p,q)[0]==joint(np.roll(p,2,axis=1),np.roll(q,2,axis=1))[0]
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
