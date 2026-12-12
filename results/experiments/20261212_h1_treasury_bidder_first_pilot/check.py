from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal as DD
import json,sys,hashlib,re
pins={"2017-01-01":"de3efef2369906a2442e34ec43ea831e045fc4c10f19afef8a9a0e25acb92beb",
      "2020-01-01":"f74711326c516ee07d1c67b7872dbb6540c7d0b39a4250283ebd6499d7561ff1",
      "2021-01-01":"74236df49c32b89ab5ed668e0e1640e683a59732f4b63961f0d9766c737e177b"}


ET=ZoneInfo("America/New_York"); UTC=ZoneInfo("UTC")
def at(d,h,tz):return datetime.combine(d,time(h),tz).astimezone(UTC)
from research.token_grammar import triscope as tr
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
r,pin=tr.hourly(Path("."),54)
t,y,prior,cut=[r[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
origin={int(x)-3600:i for i,x in enumerate(t)}
assert max(t)<at(date(2022,1,1),0,UTC).timestamp()


by={}
for k,h in pins.items():
    raw=(Path(sys.argv[1])/(k+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h
    rows=json.loads(raw)["data"]
    for row in rows:
        day=row["auction_date"]
        assert day not in by and row["security_term"]=="26-Week" and "2017-01-01"<=day<="2021-12-29"
        pdf=row["pdf_filenm_comp_results"]
        if not re.fullmatch("R_"+day.replace("-","")+r"_\d+\.pdf",pdf):continue
        for a in ("accepted","tendered"):
            assert int(row[f"comp_{a}"])==sum(int(row[f"{k}_{a}"]) for k in ("indirect_bidder","direct_bidder","primary_dealer"))
        ia=int(row["indirect_bidder_accepted"]); it=int(row["indirect_bidder_tendered"]); ca=int(row["comp_accepted"])
        assert 0<ia<=ca and 0<ia<=it
        by[day]=(bool(row["reopening"]=="Yes"),[float(row["bid_to_cover_ratio"]),ia/ca,ia/it])
assert len(by)==261
items=[]
days0=sorted(by)
for earlier,nowday in zip(days0,days0[1:]):
    d=date.fromisoformat(nowday); p=date.fromisoformat(earlier)
    assert p<d
    if (d-p).days>10:continue
    g=at(d+timedelta(days=1),0,ET)
    assert at(p+timedelta(days=1),0,ET)<g
    reop,f=by[nowday]
    for h in range(8):
        x=g+timedelta(hours=h); stamp=int(x.timestamp())
        if stamp not in origin: continue
        i=origin[stamp]; assert t[i]==stamp+3600
        items.append((i,x.date().year,d,(h,d.weekday(),g.hour,int(reop)), f,by[earlier][1]))
ind=np.array([i for i,*_ in items]); assert len(set(ind))==len(ind)
year=np.array([z[1] for z in items]); dates=np.array([z[2] for z in items])
clock=np.array([z[3] for z in items]); now=np.array([z[4] for z in items],dtype=float); lag=np.array([z[5] for z in items],dtype=float)
train=year<2020; mon=~train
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


variants={"cut":Q,"clock":fit(clock),"cover":fit(np.column_stack((clock,now[:,0]))),
          "full":fit(np.column_stack((clock,now))),"lag":fit(np.column_stack((clock,lag)))}
out={}
for name,m in [("train",train),("mon",mon),("2020",year==2020),("2021",year==2021)]:
    out[name]=dict(hours=int(m.sum()),releases=len(set(dates[m])),metrics={k:eval_(v,m) for k,v in variants.items()})
print(json.dumps(out,sort_keys=True))
