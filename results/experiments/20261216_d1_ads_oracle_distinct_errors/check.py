from pathlib import Path
from hashlib import sha1,sha256
from itertools import combinations
import json,numpy as np,sys
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
# Authoritative D1-39 content SHA from published original metrics.
# Compressed byte packaging may differ after restoring on a fresh machine.
refp=Path("daily39/private_predictions.npz")
from hashlib import sha256
h0=sha256()
with np.load(refp,allow_pickle=False) as z:
 for k in z.files:
  h0.update(k.encode());h0.update(z[k].tobytes())
assert h0.hexdigest()=="1dd3ff7f1ac3553f3d4868f60604aab4106f372665d44b077a75392673c62471"
B["PINS"]={**B["PINS"],"D1":sha256(refp.read_bytes()).hexdigest()}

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

def estimate(sign,lag):
 ix,found=B["exact"](days+lag*DAY,d);assert found.sum()==23
 return np.where(found,sign[ix],base)
def audit(preds):
 correct=preds==u[None,:]
 fix=correct&~good
 harm=~correct&good
 grows=fix.any(0)
 return dict(oracle=float(w@(good|grows)),distinct=int(grows.sum()),repaired=fix.sum(1).tolist(),harmed=harm.sum(1).tolist(),common=int(fix.all(0).sum()),by_date_overlap=(fix.astype(int)@fix.astype(int).T).tolist())
obs=np.stack([estimate(s,i) for i in [2,3]])
shift=np.stack([estimate(np.roll(s,1),i) for i in [2,3]])
cal=np.stack([estimate(np.full(23,k,bool),i) for i in [2,3] for k in [False,True]])
assert len(u)==106
print(json.dumps(dict(n=len(u),TWIN=float(w@good),observed=audit(obs),shift=audit(shift),calendar=audit(cal)),indent=2))
