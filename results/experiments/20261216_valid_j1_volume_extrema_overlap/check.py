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
result={}
for year in (2020,2021):
 sel=test&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 assert (av[sel]).all()
 yy=y[sel];thr=th[sel]
 q=[q[sel] for q in (P["twin"],P["pressure"],V["median_volume"],P["rotated"],V["rotated_volume"])]
 d=[z>thr for z in q]
 assert len({z.tobytes() for z in d})==5
 ref,ex,vol,ex0,vol0=[z==yy for z in d]
 onlyx=~ref&ex&~vol; onlyv=~ref&~ex&vol; both=~ref&ex&vol
 pred=(q[0]+q[1]+q[2])/3>thr
 witness=(q[0]+q[3]+q[4])/3>thr
 score=lambda x:float(50*(x[yy].mean()+x[~yy].mean()))
 count=lambda x:[int((x&yy).sum()),int((x&~yy).sum())]
 month=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.asarray([month==k for k in np.unique(month)],dtype=np.int64)
 ix=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 dd=lambda z:z[ix].sum(1)
 gold=ref|ex|vol; placebo=ref|ex0|vol0
 dif=gold.astype(int)-placebo.astype(int)
 delta=50*(dd(M@(dif*yy))/dd(M@yy)+dd(M@(dif*~yy))/dd(M@~yy))
 result[year]=dict(n=int(sel.sum()),individual=[score(x) for x in (ref,ex,vol)],oracles=[score(x) for x in (ref|ex,ref|vol,gold,placebo)],
  votes=[score(x==yy) for x in (pred,witness)],disagree=int((d[1]!=d[2]).sum()),corrections=[count(x) for x in (onlyx,onlyv,both)],
  damage=[count(ref&~x) for x in (ex,vol,ex|vol,pred==yy)],oracle_advantage_95=np.quantile(delta,[.025,.975]).tolist())
print(json.dumps(result,indent=2))
