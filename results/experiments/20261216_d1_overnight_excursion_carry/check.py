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
 active=Fm[:,1]>0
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
  out[year]=dict(pressure_vs_twin_CI=np.quantile(b0,[.025,.975]).tolist(),n=int(sel.sum()),active=int((sel&avail).sum()),phase_changed=int((sel&avail&paired).sum()),overnight_qualified=int((sel&avail&active).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode(r):
 z=np.log(r[:,3]/r[0,0]); d=np.log(r[-1,3]/r[24,0])
 u=np.log(r[:24,1]/r[:24,2]); threshold=4*np.median(u)
 first=z[:24]; anchor=first[-1]; direct=np.sign(anchor)
 if threshold<=0 or direct==0:return (int(np.sign(d)),0,0)
 old=np.flatnonzero(first*direct<=0)
 tail=first[old[-1]+1:] if len(old) else first
 if (tail*direct).max()<threshold:return (int(np.sign(d)),0,0)
 moves=np.diff(z[23:])
 def state(x):return 1+int(np.any((anchor+np.cumsum(x))*direct<=0))
 return (int(np.sign(d)),state(moves),state(np.roll(moves,8)))
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0) and rows.shape[1:]==(48,5)
 out=np.array([encode(r) if v else (0,0,0) for r,v in zip(rows,ok)])
 return out,ok
z=np.c_[np.full(48,100.),np.full(48,100.1),np.full(48,99.9),np.r_[np.full(24,105.),99.,np.full(22,106.),108.],np.ones(48)]
assert encode(z)==(1,2,1)
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})