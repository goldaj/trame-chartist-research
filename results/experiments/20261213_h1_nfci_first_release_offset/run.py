import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit
def digest(b): return hashlib.sha256(b).hexdigest()
def run(archive,source):
    f=Path(archive)
    assert digest(f.read_bytes())=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y","cut","prior")]
    assert len(t)==43800 and (t%3600==0).all() and (np.diff(t)>0).all() and t[0]>=1483228800 and t[-1]<1640995200
    with zipfile.ZipFile(source) as z:b=z.read("obs.,_initial_release_only.csv")
    assert digest(b)=="23ff9b52946db531f73ab3cfbacfae0f34a278eea1d4f127e111b89b80de9bdd"
    rows=list(csv.DictReader(io.StringIO(b.decode())))
    day=lambda s:np.datetime64(s,"D").astype(int)
    records={day(r["period_start_date"]):(day(r["realtime_start_date"]),float(r["NFCI"])) for r in rows}
    assert len(records)==260 and max(v[0] for v in records.values())<day("2022-01-01")
    origin=(t-3600)//86400
    x=np.zeros((len(t),5)); mask=np.zeros(len(t),bool); editions=np.zeros(len(t),int)
    for i,a in enumerate(origin):
        usable=[u for u,(r,v) in records.items() if r<a]
        if not usable:continue
        u=max(usable); r,v=records[u]; age=a-r-1
        if age<0 or age>6 or u-7 not in records or records[u-7][0]>=a:continue
        phase=(a+3)%7*2*np.pi/7
        x[i]=[age,np.sin(phase),np.cos(phase),v,v-records[u-7][1]]
        editions[i]=r;mask[i]=True
    y=y.astype(bool); off=logit(np.clip(q,1e-8,1-1e-8))
    train=t//86400<day("2019-01-01");mon=~train
    def fit(cols):
        xx=x[:,cols]; xu=xx[train&mask]
        sd=xu.std(0); assert (sd>0).all()
        xx=(xx-xu.mean(0))/sd
        xx=np.column_stack([np.ones(len(t)),xx]); f=train&mask
        def obj(beta):
            z=off[f]+xx[f]@beta
            value=np.mean(np.logaddexp(0,z)-y[f]*z)+.01*float(beta[1:]@beta[1:])
            g=xx[f].T@(expit(z)-y[f])/int(f.sum())
            g[1:]+=.02*beta[1:]
            return value,g
        res=minimize(obj,np.zeros(xx.shape[1]),jac=True,method="BFGS",options={"gtol":1e-8})
        assert res.success or np.max(np.abs(res.jac))<1e-7
        return np.where(mask,expit(off+xx@res.x),q)
    age=fit(slice(0,3)); macro=fit(slice(None))
    assert np.array_equal(age[~mask],q[~mask]) and np.array_equal(macro[~mask],q[~mask])
    y=y[mon]; p=p[mon];q=q[mon];age=age[mon];macro=macro[mon]
    def ba(ok,y):return 50*(ok[y].mean()+ok[~y].mean())
    def evaluate(candidate,base):
        ok=(candidate>p)==y; b=(base>p)==y
        rng=np.random.default_rng(9417);N=len(y);stats=[]
        for _ in range(999):
            ix=((rng.integers(0,N,size=(N+671)//672)[:,None]+np.arange(672))%N).ravel()[:N]
            z=y[ix]; stats.append(ba(ok[ix],z)-ba(b[ix],z))
        return dict(ba=ba(ok,y),brier=float(np.mean((candidate-y)**2)),
                    repairs=int((ok&~b).sum()),harms=int((~ok&b).sum()),
                    ci_delta=np.quantile(stats,[.025,.975]).tolist())
    out=dict(train=int(train.sum()),monitor=int(mon.sum()),monitor_holes=int(np.sum(np.diff(t[mon])//3600-1)),train_active=int((train&mask).sum()),
        monitor_active=int((mon&mask).sum()),train_editions=len(set(editions[train&mask])),
        monitor_editions=len(set(editions[mon&mask])),base=evaluate(q,q),
        age=evaluate(age,q),macro=evaluate(macro,q),macro_vs_age=evaluate(macro,age))
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(*sys.argv[1:])
