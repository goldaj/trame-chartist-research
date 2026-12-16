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
 codes={"displacement":pivot,"count":state,"age_on_tie":4*state+Fm[:,2],"rotated_tie":4*state+Fm[:,3]}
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
   cmp="count" if k=="age_on_tie" else "twin"
   pq=pred[cmp][sel]; base=(pq>th)==yy
   diff=good.astype(int)-base.astype(int); loss=(pq-yy)**2-(pp-yy)**2
   dd=lambda z:z[i].sum(1)
   boots=50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy))
   sc[k]=dict(ba=50*float(good[yy].mean()+good[~yy].mean()),brier=float(np.square(pp-yy).mean()),repair=int(((v!=ref)&good).sum()),harm=int(((v!=ref)&~good).sum()),cmp=cmp,delta_ba_ci=np.quantile(boots,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/den,[.025,.975]).tolist())
  out[year]=dict(n=int(sel.sum()),active=int((sel&avail).sum()),returned=int((sel&avail&both).sum()),phase_changed=int((sel&avail&paired).sum()),scores=sc)
 print(json.dumps({"train_n":int(initial.sum()),"years":out},indent=2))
if __name__=="__main__":main()
'''
import numpy as np
def encode_steps(steps):
 steps=np.asarray(steps);sign=np.sign(steps).astype(int)
 def tie_age(s):
  z=np.flatnonzero(np.cumsum(s)==0)
  return int((23-z[-1])//8+1) if z.size else 0
 return (int(np.sign(steps.sum())),int(min(2,np.count_nonzero(np.cumsum(sign)==0))),tie_age(sign),tie_age(np.roll(sign,8)))
def hour_features(B,c,a,t,h):
 rows,ok=B["gather"](c,a,t-h)
 assert h==86400 and np.all(t%h==0)
 assert B["gather"](c,a,t[:1]-h)[0].shape[1]==48
 out=np.array([encode_steps(np.diff(np.r_[r[-24,0],r[-24:,3]])) if v else (0,0,0,0) for r,v in zip(rows,ok)])
 return out,ok
a=np.r_[1,-1,np.ones(22)]
# Fixture uses ordinal rather than arithmetic ties: one equal count after different points.
b=np.r_[np.ones(8),-np.ones(8),np.ones(8)]
assert encode_steps(a)[:2]==encode_steps(b)[:2] and encode_steps(a)[2]!=encode_steps(b)[2]
exec(compile(s,"<pinned_D1_online_parent>","exec"),{"__name__":"__main__","hour_features":hour_features})
