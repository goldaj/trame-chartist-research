from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
from collections import Counter
import hashlib,json,sys
ET=ZoneInfo("America/New_York"); UTC=ZoneInfo("UTC")
pins = {
"2021-06-01":"66774be87c00996f06c69cfb1a5a09aac236961e53bf401bb70492afc3e6344e",
"2021-10-04":"467bdf9064118b67bc4e589f0f23e1e3f4d30914eac0268203b3a8424acc32bb",
"2021-11-01":"9ebf21358181cb2503ed55fc2a7b5d4c0c8c00d924be9cc64c91e6674f31f890",
"2021-11-08":"1ddf317c4fd1c37e294a5e58986840b574d7b9544e3896c3b795a6f594b17146",
}
def at(day,h,tz=ET):return datetime.combine(day, time(h), tz).astimezone(UTC)
pins.update({"2017-02-06":"449d1f2e0ea714e9d6ab44cacda9d81bbf6c0e4afa985a5a9a6e37cf19f62cd2","2018-02-05":"ba4b14443f1c141067cc78ea9e0917f916c0d84e42c6915769468d29f6017a89","2019-02-04":"98f4eed51f126bd6f1ddc3189680b92dce0e28a960c799c4d37820977752e023","2020-02-03":"09bead0e9b4a4165dd2b6841b9abd4bdbd98f177a39fa18d31b86e36b58650e0","2020-03-16":"bca674d332a525578a99ee6ed51f00f63d597664bf3aa29800b063976299eb65","2021-02-01":"0e8bd37564eb0b5115e6a7b7effc7f868f67b9f2a22fd1daed564aa48984fc98"})
from decimal import Decimal as DD
opsall=[]
for filename in sys.argv[1:]:
    fp=Path(filename); raw=fp.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==pins[fp.stem]
    ops=json.loads(raw)["seclending"]["operations"]
    counts=Counter(o["operationDate"] for o in ops if o["operationType"]=="Securities Lending")
    for o in ops:
        if o["operationType"]!="Securities Lending" or counts[o["operationDate"]]!=1 or o["auctionStatus"]!="Results":
            continue
        d=date.fromisoformat(o["operationDate"]); u=datetime.fromisoformat(o["lastUpdated"])
        if o["releaseTime"]!="12:00" or o["closeTime"]!="12:15" or u.date()!=d or u.tzinfo or not time(12,15)<=u.time()<=time(14):
            continue
        assert d<date(2022,1,1)
        rows=o["details"]
        sub=sum(r["parAmtSubmitted"] for r in rows); acc=sum(r["parAmtAccepted"] for r in rows)
        assert 0<acc<=sub
        observed=[(DD(str(r["weightedAverageRate"]))*100,r["parAmtAccepted"],r["parAmtSubmitted"]-r["parAmtAccepted"]) for r in rows if r["parAmtAccepted"]]
        maximum=max(r for r,a,b in observed)
        near=sum(b for r,a,b in observed if maximum-r<=DD("0.1"))
        unknown=sum(r["parAmtSubmitted"] for r in rows if not r["parAmtAccepted"])
        ratio=lambda x: x/(sub-acc) if sub>acc else 0
        features=(float(sum(r*a for r,a,b in observed)/acc), (sub-acc)/sub, ratio(near), ratio(unknown))
        opsall.append((d,at(d,14),features))
assert len(sys.argv)==11 and {Path(f).stem for f in sys.argv[1:]} == pins.keys()
opsall.sort()
assert len(opsall)==47 and len({d for d,g,f in opsall})==47
from research.token_grammar import triscope as tr
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
r,pin=tr.hourly(Path("."),54)
t,y,prior,cut=[r[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
origin={int(x)-3600:i for i,x in enumerate(t)}
assert max(t)<at(date(2022,1,1),0,UTC).timestamp()
items=[]
for (dp,gp,fp),(day,g,f) in zip(opsall,opsall[1:]):
    if (day-dp).days>4:continue
    for h in range(8):
        s=int(g.timestamp())+3600*h
        if s in origin:
            i=origin[s]; assert gp<g and s>=g.timestamp() and t[i]==s+3600
            items.append((i, day, day-timedelta(days=day.weekday()), [h,day.weekday(),g.hour], f, fp))
ind=np.array([i for i,*_ in items]); assert len(set(ind))==len(ind)
days=np.array([z[1] for z in items]); wk=np.array([z[2] for z in items])
clock=np.array([z[3] for z in items]); now=np.array([z[4] for z in items]); lag=np.array([z[5] for z in items])
train=days<date(2021,1,1); mon=~train
assert min(len(set(days[m])) for m in (train,mon))>=10
Y=y[ind].astype(bool); P=prior[ind]; Q=cut[ind]
offset=logit(np.clip(Q,1e-6,1-1e-6))
def fit(a):
    s=a[train].std(axis=0); X=(a-a[train].mean(axis=0))/np.where(s>0,s,1)
    X=np.column_stack((np.ones(len(X)),X)); A=X[train]; B=Y[train]; O=offset[train]
    def obj(w):
        z=O+A@w
        return float(np.sum(np.logaddexp(0,z)-B*z)+8*(w@w)), A.T@(expit(z)-B)+16*w
    opt=minimize(obj,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True)
    assert opt.success
    return expit(offset+X@opt.x)
def eval_(q,m):
    a=Y[m]; pred=q[m]>P[m]; base=Q[m]>P[m]
    return dict(ba=float((pred[a].mean()+(~pred[~a]).mean())/2),
                brier=float(np.mean((q[m]-a)**2)), fixed=int(np.sum((base!=a)&(pred==a))),
                harmed=int(np.sum((base==a)&(pred!=a))))
variants={"cut":Q,"clock":fit(clock),"fee":fit(np.column_stack((clock,now[:,0]))),
          "refused":fit(np.column_stack((clock,now[:,1]))),
          "combined":fit(np.column_stack((clock,now))),"lag":fit(np.column_stack((clock,lag)))}
out={k:eval_(v,mon) for k,v in variants.items()}
leaves=[]
for day in sorted(set(wk[mon])):
    m=mon&(wk!=day)
    leaves.append(eval_(variants["combined"],m)["ba"]-eval_(Q,m)["ba"])
print(json.dumps(dict(metrics=out, ntrain=int(train.sum()), nmon=int(mon.sum()), dtrain=len(set(days[train])),
   dmon=len(set(days[mon])), weeks=len(leaves), loo=[min(leaves),max(leaves)]),sort_keys=True))
