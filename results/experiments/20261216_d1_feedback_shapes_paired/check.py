from pathlib import Path
from hashlib import sha1
import sys,json,numpy as np
prs,ord,p,l=sys.argv[1:]
def run(file,sha,key):
 a=Path(file).read_bytes()
 assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()==sha
 s=a.decode()
 s=s.replace("s=p.decode()","s=p.decode()\ns=s.replace('  ii=np.flatnonzero','  if mode==\\\"delay7\\\":t0-=7*D\\n  ii=np.flatnonzero',1)",1)
 a0=s.index(' out={}');a1=s.index('if __name__=="__main__":main()',a0)
 s=s[:a0]+''' q=codes[KEY]
 preds={m:replay(t,h,p,side,q,y-p,elig,avail,test,m) for m in ("online","delay7","frozen")}
 ix=np.flatnonzero(test)[len(np.flatnonzero(test))//2]
 future=y.copy();future[ix:]=~future[ix:]
 for m in preds:
  cf=replay(t,h,p,side,q,future-p,elig,avail,test,m)
  span=len(t) if m=="frozen" else min(len(t),ix+(8 if m=="delay7" else 1))
  np.testing.assert_array_equal(cf[:span],preds[m][:span])
 capture(t,y,thr,test,avail,{"twin":p,**preds})
'''+s[a1:]
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"KEY":KEY,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,l]
 exec(compile(s,file,"exec"),{"__name__":"__main__","KEY":key,"capture":capture})
 assert len(got)==1
 return got[0]
A=run(prs,"06b2f03655e1294c359f96c3c0720851aa746cfa","pressure")
B=run(ord,"2a4fb059d9cf8ffb30c70e41739b26f170a68d22","clock")
for a,b in zip(A[:5],B[:5]):np.testing.assert_array_equal(a,b)
np.testing.assert_array_equal(A[-1]["twin"],B[-1]["twin"])
t,y,th,test,av,_=A
out={}
def ep(s):return int(np.datetime64(s,"s").astype("int64"))
for yr in (2020,2021):
 sel=test&av&(t>=ep(f"{yr}-01-01"))&(t<ep(f"{yr+1}-01-01"))
 yy=y[sel];limit=th[sel];base=A[-1]["twin"][sel];basec=(base>limit)==yy
 ts=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([ts==v for v in np.unique(ts)],dtype=int);i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 dd=lambda z:z[i].sum(1)
 ba=lambda z:float(50*(z[yy].mean()+z[~yy].mean()))
 row={"twin":dict(ba=ba(basec),brier=float(((base-yy)**2).mean()))}
 for k,methods in [("pressure",A[-1]),("ordinal",B[-1])]:
  online=methods["online"][sel];oc=(online>limit)==yy;row[k]={}
  for m in ("online","delay7","frozen"):
   pp=methods[m][sel];c=(pp>limit)==yy;delta=oc.astype(int)-c.astype(int)
   boots=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
   loss=(pp-yy)**2-(online-yy)**2
   row[k][m]=dict(ba=ba(c),brier=float(((pp-yy)**2).mean()),repair=int((c&~basec).sum()),harm=int((~c&basec).sum()),immediate_adv_ba_95=np.quantile(boots,[.025,.975]).tolist(),immediate_adv_brier_95=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
 out[yr]=row
print(json.dumps(out,indent=2))
