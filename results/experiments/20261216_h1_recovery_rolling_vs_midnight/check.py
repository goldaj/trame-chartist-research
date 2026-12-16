from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace('f,av=minute_hours(t,Path("input"))','f,av=recovery(B,c,a,t,h)')
assert 'f,av=recovery(B,c,a,t,h)' in src
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=3*side+f[:,0]+1; utc=3*side+f[:,3]+1
 codes=dict(roll_trend=pivot,day_trend=utc,roll=3*pivot+f[:,1]+1,rotated=3*pivot+f[:,2]+1,day=3*utc+f[:,4]+1)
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
  out[year]=dict(changed_by_rotation=int((sel&avail&(f[:,1]!=f[:,2])).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def prs(d):
 train=np.c_[np.zeros(len(d)),d.cumsum(1)]
 gap=(train-np.minimum.accumulate(train,axis=1)).max(1)-(np.maximum.accumulate(train,axis=1)-train).max(1)
 return (gap>1e-12).astype(int)-(gap<-1e-12).astype(int)
def recovery(B,c,a,t,h):
 last=t-2*h; utc=(last//86400)*86400
 assert np.all(utc<=last) and np.all(last<t-h)
 def amp(grid):
  keys=grid[:,None]-h*np.arange(23,-1,-1)
  j,v=B["exact"](c,keys)
  bars=a[j];step=np.diff(np.c_[np.zeros(len(t)),np.log(bars[:,:,3]/bars[:,0,0,None])],axis=1)
  return step,v.all(1)
 d,ok=amp(last);u,ok2=amp(utc)
 rot=np.roll(d,-8,axis=1)
 np.testing.assert_allclose(d.sum(1),rot.sum(1),atol=1e-12)
 return np.c_[np.sign(d.sum(1)).astype(int),prs(d),prs(rot),np.sign(u.sum(1)).astype(int),prs(u)],ok&ok2
z=np.zeros((1,24));z[0,[0,8,16]]=[3,-4,2]
assert prs(z)[0]==-1 and prs(np.roll(z,-8,axis=1))[0]==1
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","recovery":recovery})