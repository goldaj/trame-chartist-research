from pathlib import Path
from hashlib import sha1,sha256
from itertools import combinations
import json,numpy as np,sys
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
H=3600;DAY=24*H
E=lambda x:int(np.datetime64(x,"s").astype("int64"))
stop=E("2022-01-01")
c,a=B["read"]("H1",Path("input"),H); before=c<stop;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a);assert h==DAY
o=t-h;assert (o%DAY==0).all()
M=ok&valid&(o>=E("2021-10-01"))&(t<stop)
d=o[M];u=y[M];base=p[M]>thr[M];good=base==u
w=np.where(u,50/u.sum(),50/(~u).sum())
rows=[["2021-10-27",-0.3378],["2021-11-01",1.5591],["2021-12-07",-1.1011],["2021-12-09",0.0842],["2021-12-15",-1.7519],["2021-12-16",0.1902],["2021-12-23",0.4807]]
days=np.array([E(x[0]) for x in rows]);directions=np.array([x[1]>0 for x in rows])
out={"n":len(d),"event_editions":len(rows),"TWIN":float(w@good)}
assert len(days)==7 and directions.sum()==4 and len(d)==91
for delay,expected in [(2,57.125603864734316),(3,59.323671497584556)]:
 ix,found=B["exact"](days+delay*DAY,d)
 assert found.sum()==7
 def score(sign):
  p0=np.where(found,sign[ix],base);good0=p0==u
  delta=good0.astype(int)-good
  return dict(ba=float(w@good0),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),changed=int((p0!=base).sum()))
 real=score(directions)
 assert abs(real["ba"]-expected)<1e-10
 null=[]
 for g in combinations(range(7),4):
  s=np.zeros(7,bool);s[list(g)]=True
  null.append(score(s)["ba"])
 out["D+"+str(delay)]=dict(actual=real,calendar_always_up=score(np.ones(7,bool)),calendar_always_down=score(np.zeros(7,bool)),null_n=len(null),better_or_equal=int((np.array(null)>=real["ba"]-1e-10).sum()),null_average=float(np.mean(null)),null_median=float(np.median(null)),null_min=float(np.min(null)),null_max=float(np.max(null)))
print(json.dumps(out,indent=2))
