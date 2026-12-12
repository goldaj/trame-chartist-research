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
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
r,pin=tr.hourly(Path("."),54)
t,y,prior,cut=[r[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
origin={int(x)-3600:i for i,x in enumerate(t)}
assert max(t)<at(date(2022,1,1),0,UTC).timestamp()

items=[]
for earlier,nowday,gate in zip(days0,days0[1:],days0[2:]):
    f,l=row(nowday),row(earlier)
    d=date.fromisoformat(gate)
    if f is None or l is None:continue
    g=at(d,16,ET); nominal=at(d,15,ET); prev=at(date.fromisoformat(nowday),16,ET)
    assert prev<nominal<g
    for h in range(8):
        x=g+timedelta(hours=h); stamp=int(x.timestamp())
        if stamp not in origin: continue
        i=origin[stamp]; assert t[i]==stamp+3600
        items.append((i,x.date().year,d,(h,d.weekday(),g.hour), f,l))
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

pred=fit(clock)>P; base=Q>P
diff=(pred==Y).astype(int)-(base==Y).astype(int)
wk=np.array([day-timedelta(days=day.weekday()) for day in dates])
rows=[]
for d in sorted(set(wk[mon])):
    m=mon&(wk==d); a=m&Y;b=m&~Y
    rows.append((d.year,int(a.sum()),int(b.sum()),int(diff[a].sum()),int(diff[b].sum())))
A=np.asarray(rows)
chunks=A[:,1:]
estimate=lambda c:0.5*(c[...,2]/c[...,0]+c[...,3]/c[...,1])
total=chunks.sum(axis=0)
orig=float(estimate(total));assert abs(orig-(eval_(fit(clock),mon)["ba"]-eval_(Q,mon)["ba"]))<1e-14
rng=np.random.default_rng(12120259); boot=np.zeros((5000,4),dtype=int)
for yr in sorted(set(A[:,0])):
    g=chunks[A[:,0]==yr]; idx=rng.integers(0,len(g),size=(len(boot),len(g)))
    boot+=g[idx].sum(axis=1)
assert np.all(boot[:,:2]>0)
res=estimate(boot);leave=estimate(total-chunks)
contrib=0.5*(chunks[:,2]/total[0]+chunks[:,3]/total[1])
print(json.dumps(dict(weeks=len(chunks),mean=orig,ci=np.quantile(res,[.025,.05,.975]).tolist(),
     positive=int((contrib>0).sum()),equal=int((contrib==0).sum()),negative=int((contrib<0).sum()),
     positive_reps=float((res>0).mean()),loo=[float(leave.min()),float(leave.max())]),sort_keys=True))
