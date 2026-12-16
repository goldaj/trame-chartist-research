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
 codes=dict(no_age=pivot,exact=3*pivot+f[:,2],lossy_fixed=3*pivot+f[:,3],lossy_dynamic=3*pivot+f[:,4])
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
  out[year]=dict(changed_fixed=int((sel&avail&(f[:,2]!=f[:,3])).sum()),changed_dynamic=int((sel&avail&(f[:,2]!=f[:,4])).sum()),identity_fixed=int((sel&avail&(f[:,5]>0)).sum()),identity_dynamic=int((sel&avail&(f[:,6]>0)).sum()),dynamic_n=int((sel&avail&(f[:,7]!=8)).sum()),nontrivial=int((sel&avail&(f[:,2]!=1)).sum()),n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
from itertools import chain
def cert(xs):
 d=0; last={}
 for i,x in enumerate(xs):
  if x:
   d+=x;last[d,x]=i
 return len(xs),d,last
def combine(a,b):
 n,d,u=a; m,e,v=b
 return n+m,d+e,{**u,**{(d+lev,sg):i+n for (lev,sg),i in v.items()}}
def fromcert(c):
 _,d,last=c
 s=int(np.sign(d))
 return tuple(last[k*s,s] for k in range(1,abs(d)+1))
def stack(items):
 out=[]
 for i,s in items:
  if not s:continue
  if out and out[-1][1]!=s:out.pop()
  else:out.append((i,s))
 return out
def split(x):
 last=0; cnt=0
 for j,v in enumerate(x[:12],1):
  if v:
   cnt+=bool(last and v!=last);last=v
  if j>=4 and cnt>=4:return j
 return 8
def age(indices):
 k=sum(1 if j<8 else -1 for j in indices)
 return int(k>0)-int(k<0)+1
def enc(y):
 d=np.diff(y,axis=1)
 s=np.where(d>1e-12,1,np.where(d< -1e-12,-1,0)).tolist()
 out=[]
 for x in s:
  z=sum(x);k=split(x)
  a=cert(x)
  assert combine(cert(x[:8]),cert(x[8:]))==a
  assert combine(cert(x[:k]),cert(x[k:]))==a
  truth=fromcert(a)
  assert truth==tuple(i for i,_ in stack(enumerate(x)))
  def lossy(j):
   sub=stack(chain(stack(enumerate(x[:j])),stack(enumerate(x[j:],j))))
   assert sum(s for _,s in sub)==z
   return tuple(i for i,_ in sub)
  f,g=lossy(8),lossy(k)
  out.append((int(np.sign(z)),int(abs(z)>2),age(truth),age(f),age(g),int(f!=truth),int(g!=truth),k))
 return np.array(out)
def responses(B,c,a,t,h):
 keys=t[:,None]-h*np.arange(18,1,-1)
 assert keys.shape[1]==17 and (keys<t[:,None]-h).all()
 j,v=B["exact"](c,keys)
 bars=a[j]; z=np.log(bars[:,:,3])
 assert np.isfinite(z[v]).all()
 return enc(z),v.all(1)
assert split([1,-1,1,-1,1]+[0]*11)==5
assert split([1,0]*8)==8
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","responses":responses})
