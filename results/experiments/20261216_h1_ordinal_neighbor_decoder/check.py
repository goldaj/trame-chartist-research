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
src=src[:start]+''' pivot=27*side+f[:,0]
 pred={"cut":p,"local":replay(t,h,p,side,pivot,y-p,elig,avail,test,"online")}
 for name,sign in (("ordinal",False),("relabelled",True)):
  pred[name]=reflected(t,h,p,side,pivot,y-p,elig,avail,test,sign)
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
  out[year]=dict(changed_by_relabelling=int(np.count_nonzero((pred["ordinal"][sel]>th)!=(pred["relabelled"][sel]>th))),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary=int(len(np.unique(pivot[sel&avail]))),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def table(relabel):
 g=np.arange(27); v=np.c_[(g//9),(g//3)%3,g%3]
 if relabel:v=np.array([1,0,2])[v]
 d=np.abs(v[:,None]-v[None,:]).sum(2)
 return np.where(d==0,1.0,np.where(d==1,.5,0.0))
def reflected(t,h,p,side,g,r,eligible,av,test,relabel):
 out=p.copy(); dist=table(relabel)
 for j in np.flatnonzero(test&av):
  t0=t[j]-h
  lo=t.searchsorted(t0-30*86400,side="right");hi=t.searchsorted(t0,side="right")
  ii=lo+np.flatnonzero(eligible[lo:hi])
  assert not len(ii) or (ii[-1]<j and t[ii[-1]]<=t0)
  pp=ii[side[ii]==side[j]]
  v=dist[g[j]%27,g[pp]%27]
  prior=r[pp].sum()/(len(pp)+8)
  out[j]=np.clip(p[j]+.5*((r[pp]*v).sum()+8*prior)/(v.sum()+8),0,1)
 return out
assert table(False)[0,2]==0 and table(True)[0,2]==.5
def encode(r):
 s=np.sign(r.sum(1))+1
 a=np.sign(np.sign(r[:,:6]).sum(1))+1
 b=np.sign(np.sign(r[:,6:]).sum(1))+1
 return (9*s+3*a+b).astype(int)
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(13,1,-1)
 assert keys.shape[1]==12 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j];r=np.log(bars[:,:,3])-np.log(bars[:,:,0])
 assert np.isfinite(r[v]).all()
 return encode(r)[:,None],v.all(1)
toy=np.arange(12)[None,:]-2
assert encode(-toy)[0]==26-encode(toy)[0]
t=np.arange(12)*3600;side=np.arange(12)%2;g=np.where(side,53,0);av=np.ones(12,bool);p=np.repeat(.5,12);y=np.where(side,.6,-.6)
a=reflected(t,3600,p,side,g,y,av,av,av,False);q=y.copy();q[6:]+=1
b=reflected(t,3600,p,side,g,q,av,av,av,False)
np.testing.assert_array_equal(a[:7],b[:7]);assert np.any(a[7:]!=b[7:])
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses,"reflected":reflected})
