from pathlib import Path
from hashlib import sha1
import sys
p=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(p)}\0".encode()+p).hexdigest()=="df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b"
s=p.decode()
s=s.replace("Fm,av=minute_days(t,Path(\"input\"));avail=ok&av","Fm,av=hour_features(B,c,a,t,h);avail=ok&av")
start=s.index(" pivot=9*side")
s=s[:start]+''' pivot=3*side+Fm[:,0]+1
 state=3*pivot+Fm[:,1]
 both=Fm[:,1]>0
 paired=both&(Fm[:,2]!=Fm[:,3])
 codes={"displacement":pivot,"count":state,"revisit_time":4*state+Fm[:,2],"rotated_clock":4*state+Fm[:,3]}
 out={}; training={}
 for year in (2018,2019):
  lo=ep(f"{year}-01-01");hi=ep(f"{year+1}-01-01")
  test=(t>=lo)&(t<hi);initial=(t<lo-20*D)&avail
  assert test.any() and initial.any()
  training[year]=int(initial.sum())
  elig=initial|(test&avail)
  pred={"twin":p}
  for k,raw in codes.items():pred[k]=replay(t,h,p,side,raw,y-p,elig,avail,test,"online")
  sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01")); yy=y[sel]; th=thr[sel]
  ref=p[sel]>th; good0=ref==yy
  groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([groups==k for k in np.unique(groups)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M))); den=M.sum(1)[i].sum(1)
  sc={}
  for k,q in pred.items():
   pp=q[sel]; v=pp>th; good=v==yy
   cmp="count" if k=="revisit_time" else "displacement" if k=="count" else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  pp=pred["count"][sel]
  diff=((pp>th)==yy).astype(int)-good0.astype(int)
  b0=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
  out[year]=dict(count_vs_twin_CI=np.quantile(b0,[.025,.975]).tolist(),n=int(sel.sum()),active=int((sel&avail).sum()),returned=int((sel&avail&both).sum()),phase_changed=int((sel&avail&paired).sum()),scores=sc)
 print(json.dumps({"train_n":training,"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(close):
 near=(close>=.999)&(close<=1.001)
 e=np.flatnonzero(near & ~np.r_[True,near[:-1]])
 return (int(np.sign(close[-1]-1)),min(2,len(e)),int(e[-1]//8+1) if len(e) else 0,int(((e+8)%24).max()//8+1) if len(e) else 0)
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0)
 assert B["gather"](c,a,t[:1]-h)[0].shape[1]==48
 out=np.array([encode(r[-24:,3]/r[-24,0]) if v else (0,0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=np.full(24,1.005);a=z.copy();b=z.copy();a[6]=b[14]=1.
assert encode(a)[:2]==encode(b)[:2] and encode(a)[2]!=encode(b)[2]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})