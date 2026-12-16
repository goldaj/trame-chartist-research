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
def route(t,y,thr,P,extra):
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
  s=val[:,idx].sum(1)
  best=int(np.argmax(s))
  if s[best]>=2:index[i]=best+1
 return P[index,np.arange(len(t))],index,valid,dis
inds=np.flatnonzero(test&av); t=t[inds]; y=y[inds]; th=th[inds]
ps=np.stack([q[inds] for q in (P["twin"],P["pressure"],V["median_volume"])])
rot=np.stack([q[inds] for q in (P["twin"],P["rotated"],V["rotated_volume"])])
out={}
def ep(s):return int(np.datetime64(s,"s").astype("int64"))
for year in (2020,2021):
 sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
 yy=y[sel]; thh=th[sel]; tt=t[sel]
 w=50/np.where(yy,yy.sum(),(~yy).sum())
 months=tt.astype("datetime64[s]").astype("datetime64[M]").astype(int)
 scores={}
 for name,a in (("real",ps),("witness",rot)):
  correct=(a[:,sel]>thh)==yy
  best={}
  for k,key in (("year",np.zeros(len(tt),int)),("quarter",months//3),("month",months),("day",tt)):
   ba=0.; counts=np.zeros(3,int)
   for g in np.unique(key):
    live=key==g
    totals=correct[:,live]@w[live]
    ix=int(np.argmax(totals))
    ba+=totals[ix]; counts[ix]+=int(live.sum())
   best[k]=dict(ba=float(ba),selected=counts.tolist())
  assert best["day"]["ba"]>=best["month"]["ba"]-1e-10
  assert best["month"]["ba"]>=best["quarter"]["ba"]-1e-10
  assert best["quarter"]["ba"]>=best["year"]["ba"]-1e-10
  scores[name]=best
 out[year]=dict(n=len(tt),twin=float((((ps[0,sel]>thh)==yy)*w).sum()),oracle=scores)
print(json.dumps(out,indent=2))
