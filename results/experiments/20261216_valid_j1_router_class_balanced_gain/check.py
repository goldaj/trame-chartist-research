from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,v,p,b=sys.argv[1:]
def run(file,sha):
 frozen=Path(file).read_bytes()
 assert sha1(f"blob {len(frozen)}\0".encode()+frozen).hexdigest()==sha
 s=frozen.decode().replace(' out={}',' capture(t,y,thr,test,avail,pred)\n  return\n out={}',1)
 # Put only the capture/return inside the parent main(), suppress its summary.
 s=s.replace('  return\n out={}',' return\n out={}',1)
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):
  got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,b]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa"); vv=run(v,"9fcfcd0815d4cd41f0c1122c5b7587e988722e39")
for u,w in zip(xx[:5],vv[:5]):np.testing.assert_array_equal(u,w)
np.testing.assert_array_equal(xx[-1]["twin"],vv[-1]["twin"])
t,y,th,test,av,P=xx
V=vv[-1]
def route(t,y,thr,P,extra,balanced):
 h=86400
 assert np.all(t[1:]>t[:-1])
 ds=P>thr
 dis=np.any(ds[1:]!=ds[:1],axis=0)
 correct=ds==y
 val=(correct[1:].astype(int)-correct[:1].astype(int))
 index=np.zeros(len(t),int); valid=np.zeros(len(t),bool)
 for i in np.flatnonzero(dis):
  known=t[i]-h-extra*h
  obs=(t>known-90*h)&(t<=known)&dis&(ds[0]==ds[0,i])
  idx=np.flatnonzero(obs)
  if len(idx)<12:continue
  assert idx[-1]<i
  valid[i]=True
  hist=(t>known-90*h)&(t<=known)
  goodclass=np.bincount(y[hist].astype(int),minlength=2)
  w=(goodclass.sum()+10)/(2*(goodclass+5)) if balanced else np.ones(2)
  s=(val[:,idx]*w[y[idx].astype(int)]).sum(1)
  best=int(np.argmax(s))
  if s[best]>=2:index[i]=best+1
 return P[index,np.arange(len(t))],index,valid,dis
inds=np.flatnonzero(test&av); t=t[inds]; y=y[inds]; th=th[inds]
ps=np.stack([q[inds] for q in (P["twin"],P["pressure"],V["median_volume"])])
rot=np.stack([q[inds] for q in (P["twin"],P["rotated"],V["rotated_volume"])])
routes={"twin":(ps[0],np.zeros(len(t)),np.zeros(len(t),bool),np.zeros(len(t),bool)),
 "original":route(t,y,th,ps,0,False),"balanced":route(t,y,th,ps,0,True),"delay":route(t,y,th,ps,7,True),"rotated":route(t,y,th,rot,0,True)}
future=y.copy();mid=len(t)//2;future[mid:]=~future[mid:]
for k,v,l,b in (("original",ps,0,False),("balanced",ps,0,True),("delay",ps,7,True),("rotated",rot,0,True)):
 altered=route(t,future,th,v,l,b)
 np.testing.assert_array_equal(routes[k][1][:mid+1+l],altered[1][:mid+1+l])
out={}
for year in (2020,2021):
 sel=(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 yy=y[sel]; thh=th[sel];base=ps[0,sel];d0=base>thh; g0=d0==yy
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.asarray([months==k for k in np.unique(months)],dtype=np.int64)
 ix=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 dd=lambda z:z[ix].sum(1)
 scores={}
 for k,(q,idx,valid,dis) in routes.items():
  pp=q[sel];d=pp>thh;g=d==yy;orig=(routes["original"][0][sel]>thh)==yy;delta=g.astype(int)-orig.astype(int);loss=(base-yy)**2-(pp-yy)**2
  boot=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
  scores[k]=dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((pp-yy)**2).mean()),repair=int(((d!=d0)&g).sum()),harm=int(((d!=d0)&~g).sum()),
   eligible=int((sel&valid).sum()),disagreement=int((sel&dis).sum()),selected_count=[int((sel&(idx==i)).sum()) for i in range(3)],delta_ba_vs_original_95=np.quantile(boot,[.025,.975]).tolist(),gain_brier_95=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
 out[year]=dict(n=int(sel.sum()),scores=scores)
print(json.dumps(out,indent=2))
