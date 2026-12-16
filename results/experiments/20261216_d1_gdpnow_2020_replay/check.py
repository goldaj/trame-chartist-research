from pathlib import Path
from hashlib import sha1,sha256
from itertools import combinations
import json,numpy as np,sys
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
H=3600;DAY=24*H
E=lambda x:int(np.datetime64(x,"s").astype("int64"))
stop=E("2022-01-01"); tstop=E("2021-01-01")
c,a=B["read"]("H1",Path("input"),H); before=c<stop;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a);assert h==DAY
o=t-h;assert (o%DAY==0).all()
M=ok&valid&(o>=E("2020-10-01"))&(t<tstop)
d=o[M];u=y[M];base=p[M]>thr[M];good=base==u
w=np.where(u,50/u.sum(),50/(~u).sum())
rows=[["2020-12-04",0.0791],["2020-12-09",-0.0146],["2020-12-16",-0.1292],["2020-12-17",0.1077],["2020-12-23",-0.7209]]
days=np.array([E(x[0]) for x in rows]);directions=np.array([x[1]>0 for x in rows])
out={"n":len(d),"event_editions":len(rows),"TWIN":float(w@good)}
assert len(days)==5 and directions.sum()==2 and len(d)==91
for delay in (2,3):
 ix,found=B["exact"](days+delay*DAY,d)
 assert found.sum()==5
 def score(sign):
  p0=np.where(found,sign[ix],base);good0=p0==u
  delta=good0.astype(int)-good
  return dict(ba=float(w@good0),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),changed=int((p0!=base).sum()))
 real=score(directions)
 null=[]
 for g in combinations(range(5),2):
  s=np.zeros(5,bool);s[list(g)]=True
  null.append(score(s)["ba"])
 out["D+"+str(delay)]=dict(actual=real,calendar_always_up=score(np.ones(5,bool)),calendar_always_down=score(np.zeros(5,bool)),null_n=len(null),better_or_equal=int((np.array(null)>=real["ba"]-1e-10).sum()),null_average=float(np.mean(null)),null_median=float(np.median(null)),null_min=float(np.min(null)),null_max=float(np.max(null)))
print(json.dumps(out,indent=2))
