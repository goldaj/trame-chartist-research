import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logit
def digest(b): return hashlib.sha256(b).hexdigest()
def run(h,archive,source):
    f=Path(archive)
    assert digest(f.read_bytes())=={"H1":"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","D1":"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"}[h]
    with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y",("cut" if h=="H1" else "additive"),"prior")]
    step={"H1":3600,"D1":86400}[h]
    assert len(t)=={"H1":43800,"D1":1826}[h] and (t%step==0).all() and (np.diff(t)>0).all() and t[0]>=1483228800 and t[-1]<1640995200
    with zipfile.ZipFile(source) as z:b=z.read("obs.,_initial_release_only.csv")
    assert digest(b)=="23ff9b52946db531f73ab3cfbacfae0f34a278eea1d4f127e111b89b80de9bdd"
    rows=list(csv.DictReader(io.StringIO(b.decode())))
    day=lambda s:np.datetime64(s,"D").astype(int)
    records={day(r["period_start_date"]):(day(r["realtime_start_date"]),float(r["NFCI"])) for r in rows}
    assert len(records)==260 and max(v[0] for v in records.values())<day("2022-01-01")
    origin=(t-step)//86400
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
        full=np.where(mask,expit(off+xx@res.x),q)
        if xx.shape[1]==6:
            xx[:,4:]=0
        neutral=np.where(mask,expit(off+xx@res.x),q)
        return full,neutral
    age,_=fit(slice(0,3));macro,neutral=fit(slice(None))
    assert all(np.array_equal(a[~mask],q[~mask]) for a in (age,macro,neutral))
    y=y[mon]; p=p[mon];q=q[mon];age=age[mon];macro=macro[mon];neutral=neutral[mon]
    def ba(ok):return 50*(ok[y].mean()+ok[~y].mean())
    def evaluate(a,b):
        ok=(a>p)==y;old=(b>p)==y;diff=(a-y)**2-(b-y)**2;changes=ok!=old
        def by(v):return [int((v&(y==k)).sum()) for k in (0,1)]
        return dict(ba=ba(ok),delta_ba=ba(ok)-ba(old),brier=float(np.mean((a-y)**2)),delta_brier=float(diff.mean()),
                    brier_same=float(diff[~changes].sum()/len(y)),brier_changed=float(diff[changes].sum()/len(y)),
                    changes=int(changes.sum()),repairs=by(ok&~old),harms=by(~ok&old))
    a=evaluate(neutral,age);b=evaluate(macro,neutral);c=evaluate(macro,age)
    for k in ("delta_ba","delta_brier"):assert abs(a[k]+b[k]-c[k])<1e-12
    expected={"H1":(55.96589919392102,55.890899699793415,55.20919579361714,.24520104715448618,.2452294007602336,.2457786582353897),
              "D1":(55.10339289299338,53.93595663521381,53.17272301412033,.2474910572795157,.24698954255683828,.2483377703159583)}[h]
    actual=tuple(ba((s>p)==y) for s in (q,age,macro))+tuple(np.mean((s-y)**2) for s in (q,age,macro))
    assert max(abs(u-v) for u,v in zip(expected,actual))<1e-8
    double=((age>p)!=(neutral>p))&((neutral>p)!=(macro>p))
    print(json.dumps(dict(h=h,n=len(y),reproduced=True,refit=a,at_inference=b,total=c,double_flips=int(double.sum())),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
