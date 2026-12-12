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
    x=at(g.date()+timedelta(days=1),0,UTC); stamp=int(x.timestamp())
    assert timedelta(0)<=x-g<timedelta(days=1)
    if stamp not in origin: continue
    i=origin[stamp]; assert t[i]==stamp+daysec
    items.append((i,x.date().year,d,(d.weekday(),g.hour,int(reop)), f,by[earlier][1]))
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


cover_fit=fit(np.column_stack((clock,now[:,0])))
calendar_fit=fit(clock)
Y=y.astype(bool); P=prior; Q=cut
subset=(t-daysec>=at(date(2020,1,1),0,UTC).timestamp()); assert int(subset.sum())==730
p1=Q.copy();p1[ind[mon]]=cover_fit[mon]
p2=Q.copy();p2[ind[mon]]=calendar_fit[mon]
assert abs(eval_(p1,subset)["ba"]-.5740751952533754)<1e-14
months=np.array([datetime.fromtimestamp(int(o),UTC).strftime("%Y-%m") for o in t-daysec])
out={}
for name,base in [("twin",Q),("calendar",p2)]:
    delta=((p1>P)==Y).astype(int)-((base>P)==Y).astype(int)
    chunks=[]
    for mo in sorted(set(months[subset])):
        sel=subset&(months==mo);a=sel&Y;b=sel&~Y
        chunks.append((int(mo[:4]),int(a.sum()),int(b.sum()),int(delta[a].sum()),int(delta[b].sum())))
    A=np.asarray(chunks); C=A[:,1:]; assert len(C)==24
    estimate=lambda c:0.5*(c[...,2]/c[...,0]+c[...,3]/c[...,1])
    rng=np.random.default_rng(12120324); boot=np.zeros((6000,4),dtype=int)
    for yr in (2020,2021):
        g=C[A[:,0]==yr]; idx=rng.integers(0,len(g),size=(len(boot),len(g)))
        boot+=g[idx].sum(axis=1)
    assert np.all(boot[:,:2]>0)
    total=C.sum(axis=0); est=estimate(boot); deleted=estimate(total-C)
    point=float(estimate(total)); assert abs(point-eval_(p1,subset)["ba"]+eval_(base,subset)["ba"])<1e-14
    out[name]=dict(point=point,quantiles=np.quantile(est,[.025,.05,.975]).tolist(),positive=float((est>0).mean()),
                   loo=[float(deleted.min()),float(deleted.max())],years={str(yr):float(estimate(C[A[:,0]==yr].sum(axis=0))) for yr in (2020,2021)})
print(json.dumps(out,sort_keys=True))
