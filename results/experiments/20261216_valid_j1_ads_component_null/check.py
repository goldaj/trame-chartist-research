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
M=ok&valid&(o>=E("2020-03-17"))&(o<E("2020-07-01"))
d=o[M];u=y[M];base=p[M]>thr[M];good=base==u
w=np.where(u,50/u.sum(),50/(~u).sum())
rows=[["2020-03-19",-1],["2020-03-26",-1],["2020-03-27",1],["2020-04-02",-1],["2020-04-03",1],["2020-04-09",1],["2020-04-15",1],["2020-04-16",1],["2020-04-23",1],["2020-04-29",1],["2020-04-30",1],["2020-05-07",1],["2020-05-08",-1],["2020-05-14",1],["2020-05-15",1],["2020-05-21",1],["2020-05-28",1],["2020-05-29",1],["2020-06-04",1],["2020-06-05",1],["2020-06-11",1],["2020-06-18",-1],["2020-06-25",-1]]
days=np.array([E(x[0]) for x in rows]);s=np.array([x[1]>0 for x in rows])
assert len(days)==23 and s.sum()==17
category={"2020-03-17":"other","2020-03-19":"claims","2020-03-26":"bundle","2020-03-27":"bundle","2020-04-02":"claims","2020-04-03":"other","2020-04-09":"claims","2020-04-15":"other","2020-04-16":"claims","2020-04-23":"claims","2020-04-29":"other","2020-04-30":"bundle","2020-05-07":"claims","2020-05-08":"other","2020-05-14":"claims","2020-05-15":"other","2020-05-21":"claims","2020-05-28":"bundle","2020-05-29":"bundle","2020-06-04":"claims","2020-06-05":"other","2020-06-11":"claims","2020-06-16":"other","2020-06-18":"claims","2020-06-25":"bundle","2020-06-26":"bundle"}
groupings={name:np.array([category[x[0]]+(x[0][:7] if name=="type_month" else "") for x in rows]) for name in ("type","type_month")}
conds={name:{k:int(((v==k)&~s).sum()) for k in sorted(set(v))} for name,v in groupings.items()}
o0={"types":{name:{k:dict(n=int((v==k).sum()),down=conds[name][k]) for k in conds[name]} for name,v in groupings.items()},"n":len(d),"event_editions":len(rows),"TWIN":float(w@good)}
grp=np.unique((d-d[0])//(7*DAY),return_inverse=True)[1]
rng=np.random.default_rng(20261216)
jj=rng.integers(grp.max()+1,size=(4000,grp.max()+1))
f=lambda x:np.bincount(grp,weights=x)[jj].sum(1)
N1,N0=f(u),f(~u)
assert (N1>0).all() and (N0>0).all()
for lag in (2,3):
 ix,found=B["exact"](days+lag*DAY,d)
 assert found.sum()==23
 def pred(sign):
  return np.where(found,sign[ix],base)
 def score(sign):
  p0=pred(sign);good0=p0==u
  delta=good0.astype(int)-good
  ci=50*(f(delta*u)/N1+f(delta*~u)/N0)
  return dict(ba=float(w@good0),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),changed=int((p0!=base).sum()),ci=np.quantile(ci,[.025,.975]).tolist(),lower_absolute_95=float(np.quantile(50*(f(good0&u)/N1+f(good0&~u)/N0),.05)))
 observed=score(s)
 loc=np.flatnonzero(found)[np.argsort(ix[found])]
 a=score(np.ones(23,bool));b=score(np.zeros(23,bool))
 effect=np.where(u[loc],-w[loc],w[loc])
 combo=np.array(list(combinations(range(23),6)))
 null=a["ba"]+effect[combo].sum(1)
 allnull={}
 for name,v in groupings.items():
  b0=np.ones(len(combo),bool)
  for k,nk in conds[name].items():b0&=((v==k)[combo].sum(1)==nk)
  q=null[b0]
  assert len(q)>0
  allnull[name]=dict(n=len(q),better_or_equal=int((q>=observed["ba"]-1e-10).sum()),median=float(np.median(q)),fixed_sign_groups=sum(n==0 or n==int((v==k).sum()) for k,n in conds[name].items()))

 assert len(null)==100947
 o0[str(lag)]=dict(observed=observed,calendar_up=a,calendar_down=b,conditioned=allnull,null_n=len(null),better_or_equal=int((null>=observed["ba"]-1e-10).sum()),null_median=float(np.median(null)),null_min_max=[float(null.min()),float(null.max())])
print(json.dumps(o0,indent=2,allow_nan=False))
