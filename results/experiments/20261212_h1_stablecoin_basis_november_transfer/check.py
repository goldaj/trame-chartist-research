from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from datetime import datetime,timezone
from decimal import Decimal as D
from collections import Counter
import json,sys,io,zipfile,csv
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
pairs=("USDCUSDT","BUSDUSDT","TUSDUSDT"); h=3_600_000
utc=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())*1000

archive_pin={"BUSDUSDT":"d745f40dadfd83378e96c1b0767497ccca468a46a648ef89f6a2df131d1d2c91",
     "USDCUSDT":"31aad0eb04dc26dabf90616d5e56d0f32ad0a036977b49b5dba696ec67b0f1d0",
     "TUSDUSDT":"1ed32aad0b2dcd140eec9064847f104059c53648c63ce041d7e7f01e08c320d7"}
monitor_pin={"BUSDUSDT":"c8ad4e35f7c9ef92f40c258d713a0fbba5933d3b1993508272e545114de1dd6a","TUSDUSDT":"c8bd5104bfc77294368a1ad2565a047129f788d0ff5eb2a31d1760c028391084","USDCUSDT":"78fc31103a239a805e12131428cc4f1d48eb0bd4e0478908487c4bb0d7eb3ff0"}
def get(pair,month,lo,hi):
    frozen=archive_pin[pair] if month=="2020-03" else monitor_pin[pair]
    name=f"{pair}-1h-{month}.zip"; u=f"https://data.binance.vision/data/spot/monthly/klines/{pair}/1h/{name}"
    try:
        if (out/name).is_file():
            expected=frozen;raw=(out/name).read_bytes()
        else:
            with urlopen(u+".CHECKSUM",timeout=8) as f:
                expected=f.read(1024).decode().split()[0]
            with urlopen(u,timeout=8) as f:
                raw=f.read(1000001)
            assert expected==frozen
    except URLError as e:
        return pair,{"error":type(e).__name__,"status":getattr(e,"code",None)},{}
    assert len(raw)<=1000000 and sha256(raw).hexdigest()==expected
    (out/name).write_bytes(raw)
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist();assert names==[name.replace(".zip",".csv")]
        assert z.getinfo(names[0]).file_size<1000000
        rows=list(csv.reader(io.StringIO(z.read(names[0]).decode())))
    x={}; seen=set(); quarantined=[]
    for r in rows:
        a,b=int(r[0]),int(r[6]); assert a%h==0 and lo<=a<hi and a not in seen
        seen.add(a)
        if b!=a+h-1:
            quarantined.append([datetime.fromtimestamp(a/1000,timezone.utc).isoformat(),b-a]);continue
        if int(r[8]) and D(r[5])>0:
            x[b+1]=D(r[4]);assert x[b+1]>0
    return pair,{"sha":expected,"bars":len(seen),"traded":len(x),"quarantine":quarantined,"missing":[datetime.fromtimestamp(a/1000,timezone.utc).isoformat() for a in range(lo,hi,h) if a not in seen]},x
from datetime import date,time,timedelta
from zoneinfo import ZoneInfo
ET=ZoneInfo("America/New_York"); UTC=ZoneInfo("UTC")
def at(d,h0,tz):return datetime.combine(d,time(h0),tz).astimezone(UTC)
from research.token_grammar import triscope as tr
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
r,pin=tr.hourly(Path("."),54)
t,y,prior,cut=[r[k] for k in ("t","y","prior","cut")]
assert len(t)==43800 and pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381"
origin={int(x)-3600:i for i,x in enumerate(t)}
assert max(t)<at(date(2022,1,1),0,UTC).timestamp()



ind=[]; flags=[]; now=[]; lag=[]; mdata={}
def feats(x,t):
    a=sorted(k[t] for k in x)
    bins={(v>D("1.0005"))-(v<D(".9995")) for v in a}
    return [float((a[1]-1)*10000),float((a[-1]-a[0])*10000),int(len(bins)>1)]
for month,end in [("2020-03","2020-04-01"),("2021-11","2021-12-01")]:
    lo=utc(month+"-01"); hi=utc(end)
    with ThreadPoolExecutor(max_workers=2) as pool:
        result=list(pool.map(lambda p:get(p,month,lo,hi),pairs))
    mdata[month]={p:q for p,q,x in result}
    data=[x for p,q,x in result]
    joined=sorted(set.intersection(*(set(x) for x in data)))
    for t0 in joined:
        if t0-h not in joined or t0+h>=utc("2022-01-01"):continue
        stamp=t0//1000
        if stamp not in origin:continue
        i=origin[stamp];assert t[i]==stamp+3600
        ind.append(i);flags.append(month=="2020-03");now.append(feats(data,t0));lag.append(feats(data,t0-h))
if not ind or sum(flags)==len(flags):
    print(json.dumps({"meta":mdata,"outcome":"no common input"},sort_keys=True));sys.exit(0)
assert len(ind)==len(set(ind))
ind=np.asarray(ind);train=np.asarray(flags,dtype=bool);mon=~train
now=np.asarray(now);lag=np.asarray(lag)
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



variants={"cut":Q,"constant":fit(np.zeros((len(ind),1))),"center":fit(now[:,:1]),"disp":fit(now[:,1:]),
          "both":fit(now),"lag":fit(lag)}
print(json.dumps(dict(meta=mdata,train=int(train.sum()),mon=int(mon.sum()),result={k:eval_(v,mon) for k,v in variants.items()}),sort_keys=True))
