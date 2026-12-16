from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 paired=Fm[:,1]!=Fm[:,2]
 codes={"displacement":pivot,"pressure":3*pivot+Fm[:,1]+1,"rotated":3*pivot+Fm[:,2]+1}
 pred={"twin":p}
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
   cmp="rotated" if k=="pressure" else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  q=pred["pressure"][sel]
  d0=((q>th)==yy).astype(int)-good0.astype(int)
  b0=50*(dd(M@(d0*yy))/dd(M@yy)+dd(M@(d0*~yy))/dd(M@~yy))
  out[year]=dict(pressure_vs_twin_CI=np.quantile(b0,[.025,.975]).tolist(),n=int(sel.sum()),active=int((sel&avail).sum()),phase_changed=int((sel&avail&paired).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(r):
 d=np.sign(r[:,3]-r[:,0]); v=r[:,4]
 z=np.r_[d[:-1]*d[1:]<0,False]
 def coeff(k):
  idx=np.flatnonzero(d==k)
  if not len(idx): return (0.,0.)
  m=z[idx]; x=v[idx]
  if m.all() or not m.any(): return (0.,0.)
  ranks=(x[:,None]>x).sum(1)+.5*(x[:,None]==x).sum(1)
  u=np.roll(ranks,max(1,len(idx)//3))
  return ((ranks[m].mean()-ranks[~m].mean())/len(idx),(u[m].mean()-u[~m].mean())/len(idx))
 a,b=coeff(1);c,d0=coeff(-1)
 return (int(np.sign(r[-1,3]-r[0,0])),int(np.sign(a-c)),int(np.sign(b-d0)))
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1:]==(48,5)
 out=np.array([encode(r[-24:]) if v else (0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=np.array([[10,12,9,11,i] for i in range(24)],float)
z[3:7,3]=9
assert encode(z)==encode(z*np.array([1.,1.,1.,1.,3.]))
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
