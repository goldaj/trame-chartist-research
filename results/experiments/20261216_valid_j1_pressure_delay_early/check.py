from pathlib import Path
from hashlib import sha1
import sys,json,numpy as np
prs,ord,p,l=sys.argv[1:]
def run(file,sha,key,early):
 a=Path(file).read_bytes()
 assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()==sha
 s=a.decode()
 s=s.replace("s=p.decode()","s=p.decode()\ns=s.replace('  ii=np.flatnonzero','  if mode==\\\"delay7\\\":t0-=7*D\\n  ii=np.flatnonzero',1)",1)
 if early:
  edit="s=s.replace(\" initial=tr&avail\",\" test=(t>=ep('2018-01-01'))&(t<ep('2020-01-01'))\\n initial=(t<ep('2018-01-01')-20*D)&avail\")"
  s=s.replace("start=s.index",edit+"\nstart=s.index",1)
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
out={}
def ep(s):return int(np.datetime64(s,"s").astype("int64"))
sha="06b2f03655e1294c359f96c3c0720851aa746cfa"
for early,years in ((True,(2018,2019)),(False,(2020,2021))):
 t,y,th,test,av,methods=run(prs,sha,"pressure",early)
 for yr in years:
  sel=test&av&(t>=ep(f"{yr}-01-01"))&(t<ep(f"{yr+1}-01-01"))
  yy=y[sel];limit=th[sel];base=methods["twin"][sel];basec=(base>limit)==yy
  ts=t[sel].astype("datetime64[s]").astype("datetime64[M]")
  M=np.array([ts==v for v in np.unique(ts)],dtype=int);i=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
  dd=lambda z:z[i].sum(1)
  ba=lambda z:float(50*(z[yy].mean()+z[~yy].mean()))
  row={}
  for k in ("online","delay7","twin"):
   p0=methods[k][sel];c=(p0>limit)==yy
   b=50*(dd(M@(c&yy))/dd(M@yy)+dd(M@(c&~yy))/dd(M@~yy))
   row[k]=dict(ba=ba(c),lower_block95=float(np.quantile(b,.05)),brier=float(((p0-yy)**2).mean()),repair=int((c&~basec).sum()),harm=int((~c&basec).sum()))
  out[yr]=dict(n=len(yy),values=row)
print(json.dumps(out,indent=2))
