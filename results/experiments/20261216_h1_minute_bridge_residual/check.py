from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
i0=src.index("   emit=lambda step:")
i1=src.index("\n  with gzip.open",i0)
src=src[:i0]+'''   out[since+3600]=tuple(bridge(x))'''+src[i1:]
src=src.replace("(0,)*6","(0,)*4")
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=9*side+3*(f[:,0]+1)+f[:,1]+1
 codes=dict(area=pivot,half_area=3*pivot+f[:,2]+1,rotated_phase=3*pivot+f[:,3]+1)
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
def bridge(x):
 y=np.log(x);d=np.diff(y)
 dx=y[-1]-y[0]
 def sg(v):return int(v>1e-12)-int(v< -1e-12)
 def amps(values):
  q=np.cumsum(values)-dx*np.arange(1,61)/60
  return sg(q.sum()),sg(q[30:].sum()-q[:30].sum())
 main,half=amps(d)
 _,w=amps(np.roll(d,20))
 return sg(dx),main,half,w
z=np.ones(61);z[1:12]=2
a=bridge(z);b=bridge(z[::-1]);assert a[:2]==b[:2] and a[2]==-b[2] and a[2]!=0 and bridge(7*z)==a
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","bridge":bridge})
