from pathlib import Path
from hashlib import sha1
import sys
a=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=a.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
lo=src.index("   x=np.array([a[0][0]]")
hi=src.index("  with gzip.open",lo)
src=src[:lo]+'''   out[since+3600]=encode(a)
'''+src[hi:]
src=src.replace('a.append((float(row[1]),float(row[4])))','a.append((float(row[1]),float(row[4]),float(row[5])))').replace('(0,)*6','(0,)*4')
lo=src.index(" n=lambda col:")
src=src[:lo]+''' codes={k:9*side+f[:,i] for i,k in enumerate(("midday","volume","rotate"))}
 pred={"cut":p}
 for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
 out={}
 for year in (2020,2021):
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel]
  ref=p[sel]>th; good0=ref==yy
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M))); den=M.sum(1)[i].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; v=pp>th; good=v==yy
   diff=good.astype(int)-good0.astype(int); loss=(p[sel]-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),cut_quartiles=np.quantile(f[sel&avail,3],[.25,.5,.75]).tolist(),noon_tokens=int((sel&avail&(f[:,0]!=f[:,1])).sum()),rotation_tokens=int((sel&avail&(f[:,1]!=f[:,2])).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(rows):
 a=np.asarray(rows,dtype=float); v=a[:,2]
 assert (v>=0).all() and np.isfinite(v).all()
 def med(x):
  d=np.cumsum(x);return int(np.clip(np.searchsorted(d,d[-1]*.5)+1,1,59)) if d[-1]>0 else 30
 def token(k):
  return 3*(int(np.sign(a[k-1,1]-a[0,0]))+1)+int(np.sign(a[-1,1]-a[k,0]))+1
 k=med(v)
 return token(30),token(k),token(med(np.roll(v,20))),k
x=np.column_stack([np.arange(60),np.r_[np.arange(59)+1,35],np.arange(60)**7])
y=x.copy();y[:,2]=x[::-1,2]
assert encode(x)[3]!=encode(y)[3] and x[:,2].sum()==y[:,2].sum()
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","encode":encode})
