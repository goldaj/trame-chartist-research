from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
import json,sys,numpy as np
ret,analog,parent,base=sys.argv[1:]
cache={}
def emit(key,t,y,p,thr,pred,avail):cache[key]=tuple(np.array(z) for z in (t,y,p,thr,avail)),pred
def replay(path,sha,which):
 b=Path(path).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==sha
 s=b.decode()
 mark=" out={}\n for year"
 assert s.count(mark)==1
 s=s.replace(mark,f" capture({which!r},t,y,p,thr,pred,avail)\n"+mark)
 s=s.replace('{"__name__":"__main__",','{"capture":capture,"__name__":"__main__",')
 assert '"capture":capture' in s
 old=sys.argv
 try:
  with redirect_stdout(StringIO()):
   sys.argv=[path,parent,base];exec(compile(s,"<pinned_expert>","exec"),{"__name__":"__main__","capture":emit})
 finally:sys.argv=old
replay(ret,"7c10a0afc2f34cd75ba470088587e22abe1745d9","ret")
replay(analog,"947f8f91daa4a1aec1e6e5e818bfc748d56ca3f2","analog")
z,r=cache["ret"];z1,a=cache["analog"]
for q,r1 in zip(z,z1):np.testing.assert_equal(q,r1)
t,y,p,th,ok=z;result={}
expect={2020:[56.651888090506034,59.72634153799113,59.298272435407426,55.89512306986699],
        2021:[55.69759057862165,50.147209036832294,51.443549840773905,54.3336537883795]}
for year in (2020,2021):
 ep=lambda s:int(np.datetime64(s,'s').astype('int64'))
 sel=(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
 yy=y[sel];ref=p[sel]>th[sel];wrong=ref!=yy
 X=[r["count"],a["fixed_slots"],a["warp"]]
 P=np.stack([q[sel]>th[sel] for q in X],axis=1);A=P!=ref[:,None]
 ba=lambda c:50*float(c[yy].mean()+c[~yy].mean())
 np.testing.assert_allclose([ba(~wrong),*(ba(c==yy) for c in P.T)],expect[year],rtol=0,atol=1e-8)
 assert ok[sel].all()
 key=A.astype(int)@np.array([1,2,4]);total=A.sum(1)
 count=lambda k:dict(repair=int((k&wrong).sum()),harm=int((k&~wrong).sum()))
 out={str(k):count(key==k) for k in range(1,8)}
 d=lambda flip:ba((ref^flip)==yy)
 result[year]=dict(n=int(sel.sum()),cut=ba(~wrong),oracle=ba(~wrong|(total>0)),majority=d(total>=2),
    allagree=d(total==3),any=d(total>=1),patterns=out,repairs_by_number_voting={str(k):count(total==k) for k in (1,2,3)})
print(json.dumps(result,indent=2))
