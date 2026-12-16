from pathlib import Path
from hashlib import sha1
import numpy as np
import sys
def route(t,y,thr,P,extra,mode):
 h=3600
 assert np.all(t[1:]>t[:-1])
 ds=P>thr
 dis=np.any(ds[1:]!=ds[:1],axis=0)
 correct=ds==y
 val=(correct[1:].astype(int)-correct[:1].astype(int))
 index=np.zeros(len(t),int); valid=np.zeros(len(t),bool)
 for i in np.flatnonzero(dis):
  known=t[i]-h-extra*86400
  obs=(t>known-30*86400)&(t<=known)&dis&(ds[0]==ds[0,i])
  idx=np.flatnonzero(obs)
  if len(idx)<24:continue
  assert idx[-1]<i
  valid[i]=True
  s=val[:,idx].sum(1)
  if mode!="pool":
   valid[i]=False
   a,b=(idx[t[idx]<=known-15*86400],idx[t[idx]>known-15*86400]) if mode=="halves" else (idx[::2],idx[1::2])
   if min(len(a),len(b))<12:continue
   valid[i]=True
   mask=(val[:,a].sum(1)>=1)&(val[:,b].sum(1)>=1)
   s=np.where(mask,s,-999999)
  best=int(np.argmax(s))
  if s[best]>=3:index[i]=best+1
 return P[index,np.arange(len(t))],index,valid,dis

a=Path(sys.argv.pop(1)).read_bytes()
assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()=="641b3d5796e5812bb830574daf8bcdbac276dade"
src=a.decode()
lo=src.index(" result={}")
hi=src.index(' print(json.dumps',lo)
src=src[:lo]+''' ii=np.flatnonzero(test&avail)
 tt=t[ii]; lab=y[ii]; threshold=thr[ii]
 assert len(ii)==17520
 menu=np.vstack([p[ii]]+[pred[k,"online"][ii] for k in names])
 cases=(("pool",0,"pool"),("chronological_halves",0,"halves"),("interleaved_halves",0,"interleaved"),("chronological_delay",7,"halves"))
 routes={k:route(tt,lab,threshold,menu,n,mode) for k,n,mode in cases}
 fake=lab.copy(); ix=len(lab)//2; fake[ix:]=~fake[ix:]
 for k,n,mode in cases:
  changed=route(tt,fake,threshold,menu,n,mode)
  np.testing.assert_array_equal(routes[k][1][:ix+1+n*24],changed[1][:ix+1+n*24])
 d=menu>threshold
 votes=d.sum(0)
 q_vote=np.where(2*votes==len(menu),d[0],2*votes>len(menu))
 result={}
 for year in (2020,2021):
  sel=(tt>=ep(f"{year}-01-01"))&(tt<ep(f"{year+1}-01-01"))
  yy=lab[sel]; th=threshold[sel]; base=menu[0,sel]; good=(base>th)==yy
  stats={"cut":{"ba":float(50*(good[yy].mean()+good[~yy].mean())),"brier":float(((base-yy)**2).mean())},
  "vote":{"ba":float(50*((q_vote[sel]==yy)[yy].mean()+(q_vote[sel]==yy)[~yy].mean()))}}
  month=tt[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.asarray([month==k for k in np.unique(month)],dtype=np.int64)
  i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
  dd=lambda z:z[i].sum(1)
  for k,(q,idx,valid,dis) in routes.items():
   pp=q[sel];g=(pp>th)==yy; compare=(routes["pool"][0][sel]>th)==yy; delta=g.astype(int)-compare.astype(int)
   boots=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
   loss=(base-yy)**2-(pp-yy)**2
   stats[k]=dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((pp-yy)**2).mean()),eligible=int((sel&valid).sum()),disagreement=int((sel&dis).sum()),repairs=int((g&~good).sum()),harms=int((~g&good).sum()),selected=[int((sel&(idx==i)).sum()) for i in range(len(menu))],delta_ba_vs_pool_95=np.quantile(boots,[.025,.975]).tolist(),gain_brier_95=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
  result[year]=dict(n=int(sel.sum()),scores=stats)
'''+src[hi:]
src=src.replace('{"__name__":"__main__"})','{"__name__":"__main__","route":route})')
exec(compile(src,"<pinned_feedback>", "exec"),{"__name__":"__main__","route":route})
