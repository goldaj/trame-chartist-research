from pathlib import Path
from hashlib import sha1
import sys
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(parent)}\0".encode()+parent).hexdigest()=="e7f10f315261c42d0c0324501eac38d6bacb5002"
src=parent.decode()
src=src.replace("ii=np.flatnonzero(eligible&(t>t0-30*D)&(t<=t0))","lo=t.searchsorted(t0-30*D,side='right'); hi=t.searchsorted(t0,side='right')\n  ii=lo+np.flatnonzero(eligible[lo:hi])")
src=src.replace("float(row[1]),float(row[4])","float(row[1]),float(row[4]),float(row[5])")
start=src.index("   emit=lambda")
end=src.index("  with gzip",start)
src=src[:start]+"""   v=np.array([p[2] for p in a]).reshape(6,10).sum(1)
   con, pos, rot=volume_code(v)
   out[since+3600]=(int(np.sign(x[-1]-x[0])),con,pos,rot,0,0)
"""+src[end:]
start=src.index(" n=lambda col:")
src=src[:start]+''' pivot=6*side+2*(f[:,0]+1)
 codes=dict(displacement=pivot,concentration=pivot+f[:,1],location=3*(pivot+f[:,1])+f[:,2],rotated=3*(pivot+f[:,1])+f[:,3])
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
  paired={}
  for k,cmp in (("concentration","displacement"),("location","concentration"),("location","rotated")):
   q=pred[k][sel]; z=pred[cmp][sel]
   d=((q>th)==yy).astype(int)-((z>th)==yy).astype(int)
   b=50*(dd(M@(d*yy))/dd(M@yy)+dd(M@(d*~yy))/dd(M@~yy))
   loss=(z-yy)**2-(q-yy)**2
   paired[k+"_vs_"+cmp]=dict(ba_ci=np.quantile(b,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(paired=paired,n=int(sel.sum()),active=int((sel&avail).sum()),vocabulary={k:int(len(np.unique(raw[sel&avail]))) for k,raw in codes.items()},scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
def volume_code(v):
 total=float(v.sum())
 high=int(total>0 and sorted(v)[-1]+sorted(v)[-2]>total/2)
 pos=lambda u: 1+int(u[3:].max()>u[:3].max())-int(u[3:].max()<u[:3].max())
 return high,pos(v),pos(v[[4,5,0,1,2,3]])
import numpy as np
aa,bb=volume_code(np.array([10,1,1,1,1,1])),volume_code(np.array([1,1,1,10,1,1]))
assert aa[0]==bb[0] and aa[1]!=bb[1]
exec(compile(src,"<pinned_H1_m1_parent>","exec"),{"__name__":"__main__","volume_code":volume_code})
