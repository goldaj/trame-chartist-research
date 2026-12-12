from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal as DD
import json,sys,hashlib
pins={"tgcr":"bfc15a68197f015de729ac3cfe690b008f07671a109143575a694b8157ec0fec",
      "bgcr":"39b8a64dd1ad1e916ef4042120e502bbc92770e9d2b982b25e86087977fca76a",
      "sofr":"64eb0df9bfbc1bcc7de5658ace99a9b96d418ca3477a98beed2dbeb6fca95205"}

data={}
for k,h in pins.items():
    raw=(Path(sys.argv[1])/(k+".json")).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    rows=json.loads(raw,parse_float=DD)["refRates"]
    data[k]={r["effectiveDate"]:r for r in rows}
assert len({tuple(sorted(v)) for v in data.values()})==1
days0=sorted(data["sofr"]); assert len(days0)==938 and days0[-1]=="2021-12-30"
def row(day):
    rr=[data[k][day] for k in ("tgcr","bgcr","sofr")]
    if any(x.get("footnoteId") or x.get("revisionIndicator") for x in rr):return None
    t, b, s=rr
    return (s["percentRate"],s["percentRate"]-t["percentRate"],
            s["percentPercentile99"]-s["percentRate"],s["percentPercentile99"]-t["percentPercentile99"])
ET=ZoneInfo("America/New_York"); UTC=ZoneInfo("UTC")
def at(d,h,tz):return datetime.combine(d,time(h),tz).astimezone(UTC)
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
daysec=86400; H=3600
r,pin=tr.daily_record(Path("."),38)
t,y,prior,cut=[r[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
u,vv=read("H1",Path("input"),H);cx=dict(zip(u,vv[:,3]))
check_midnight(int(at(date(2021,11,7),0,UTC).timestamp()))
assert all(t0%daysec==0 and all(t0-j*H in cx for j in range(48)) and bool(z)==(cx[t0]>cx[t0-daysec]) for t0,z in zip(t,y))
origin={int(x)-daysec:i for i,x in enumerate(t)}
assert max(t)<at(date(2022,1,1),0,UTC).timestamp()
items=[]
for earlier,nowday,gate in zip(days0,days0[1:],days0[2:]):
    f,l=row(nowday),row(earlier)
    d=date.fromisoformat(gate)
    if f is None or l is None:continue
    g=at(d,16,ET); nominal=at(d,15,ET); prev=at(date.fromisoformat(nowday),16,ET)
    assert prev<nominal<g
    x=at(d+timedelta(days=1),0,UTC); stamp=int(x.timestamp())
    assert timedelta(0)<x-g<timedelta(days=1)
    if stamp not in origin: continue
    i=origin[stamp]; assert t[i]==stamp+daysec
    items.append((i,x.date().year,d,(d.weekday(),(d-date.fromisoformat(nowday)).days), f,l))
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

variants={"twin":Q,"clock":fit(clock),"median":fit(np.column_stack((clock,now[:,:2]))),
          "full":fit(np.column_stack((clock,now))),"lag":fit(np.column_stack((clock,lag)))}
weak=np.abs(Q-P)<=.02
for key in ("clock","full","lag"):variants[key+"_weak"]=np.where(weak,variants[key],Q)
out={}
for name,m in [("train",train),("mon",mon),("2020",year==2020),("2021",year==2021)]:
    out[name]=dict(days=int(m.sum()),weak=int((m&weak).sum()),metrics={k:eval_(v,m) for k,v in variants.items()})
subset=(t-daysec>=at(date(2020,1,1),0,UTC).timestamp())
Y=y.astype(bool); P=prior; Q=cut
whole={}
for key,qs in variants.items():
    p=Q.copy();p[ind[mon]]=qs[mon]
    whole[key]=eval_(p,subset)
out["whole"]=dict(days=int(sum(subset)),metrics=whole)
print(json.dumps(out,sort_keys=True))
