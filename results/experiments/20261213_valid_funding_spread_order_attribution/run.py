import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
def run(h,ref,btc_folder,eth_folder):
    step={'H1':3600,'D1':86400}[h]
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=={'H1':'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546','D1':'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'}[h]
    with np.load(f,allow_pickle=False) as z:t,y,p,q=[z[k] for k in ("t","y","prior",("cut" if h=="H1" else "additive"))]
    assert len(t)=={'H1':43800,'D1':1826}[h] and (t%step==0).all() and (np.diff(t)>0).all() and t.max()<1640995200
    period=np.arange(np.datetime64("2020-01"),np.datetime64("2022-01"),dtype="datetime64[M]")
    def series(asset,folder):
        n={}
        for m in period:
            file=Path(folder)/f"{asset}USDT-fundingRate-{m}.zip"
            raw=file.read_bytes()
            assert hashlib.sha256(raw).hexdigest()==Path(str(file)+".CHECKSUM").read_text().split()[0].lower()
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                names=z.namelist();assert len(names)==1
                r=csv.DictReader(io.StringIO(z.read(names[0]).decode()))
                for row in r:
                    exact=int(row["calc_time"]);slot=exact//28800000
                    val=float(row["last_funding_rate"]);stamp=exact%28800000
                    assert row["funding_interval_hours"]=="8" and stamp<=1000 and exact<1640995200000 and np.isfinite(val) and slot not in n
                    n[slot]=(exact,val)
        return n
    btc=series("BTC",btc_folder);eth=series("ETH",eth_folder)
    shared={k:(btc[k][0],eth[k][1]-btc[k][1]) for k in btc.keys()&eth.keys() if btc[k][0]==eth[k][0]}
    assert len(shared)==2193 and len(btc)==len(eth)==2193
    x=np.zeros((len(t),6));mask=np.zeros(len(t),bool); latest=np.zeros(len(t),int)
    off=logit(np.clip(q,1e-8,1-1e-8))
    x[:,0]=off-logit(np.clip(p,1e-8,1-1e-8))
    perm=[0,2,4,1,3,5]
    for i,close in enumerate(t):
        gate=(close-step-7200)*1000; last=gate//28800000
        if last in shared and shared[last][0]>gate:last-=1
        r=[shared.get(k) for k in range(last-5,last+1)]
        if None in r:continue
        assert max(z[0] for z in r)<=gate
        vals=np.array([z[1] for z in r]);pv=vals[perm]
        x[i,1:]=[vals.mean(),vals.std(),(gate+7200000-r[-1][0])/3600000,vals[3:].mean()-vals[:3].mean(),pv[3:].mean()-pv[:3].mean()]
        mask[i]=True;latest[i]=r[-1][0]
    ts=lambda d:np.datetime64(d,"s").astype(int)
    mon=(t>=ts("2021-01-01"))&(t<ts("2022-01-01"));tr=mask&(t>=ts("2020-01-01"))&(t<ts("2021-01-01"))
    y=y.astype(bool);base=q>p
    def fit(cols):
        xx=x[:,cols]; xu=xx[tr]; sd=xu.std(0);assert (sd>0).all()
        xx=np.column_stack([np.ones(len(t)),(xx-xu.mean(0))/sd])
        def objective(beta):
            z=off[tr]+xx[tr]@beta
            loss=np.mean(np.logaddexp(0,z)-y[tr]*z)+.01*float(beta[1:]@beta[1:])
            g=xx[tr].T@(expit(z)-y[tr])/int(tr.sum());g[1:]+=.02*beta[1:]
            return loss,g
        res=minimize(objective,np.zeros(xx.shape[1]),jac=True,method="BFGS",options={"gtol":1e-8})
        assert res.success or np.max(np.abs(res.jac))<1e-7
        r=np.where(mask,expit(off+xx@res.x),q)
        assert np.array_equal(r[~mask],q[~mask])
        return r, res.x,xu.mean(0),sd,xx
    pc=[0,1,2,3] if h=="H1" else [0,1,2]
    basefit,*_=fit(pc)
    actual,beta,mu,sd,xx=fit(pc+[4])
    shuffled,*_=fit(pc+[5])
    xx[:, -1]=0
    neutral=np.where(mask,expit(off+xx@beta),q)
    xx[:, -1]=(x[:,5]-mu[-1])/sd[-1]
    fixedperm=np.where(mask,expit(off+xx@beta),q)
    assert all(np.array_equal(k[~mask],q[~mask]) for k in (basefit,actual,shuffled,neutral,fixedperm))
    yt=y[mon]; n=len(yt); prior=p[mon]
    def ba(ok):return 50*(ok[yt].mean()+ok[~yt].mean())
    def evaluate(a,b):
        a,b=a[mon],b[mon]
        ok=(a>prior)==yt;old=(b>prior)==yt
        def by(v):return [int((v&(yt==k)).sum()) for k in (0,1)]
        return dict(ba=ba(ok),delta_ba=ba(ok)-ba(old), brier=float(np.mean((a-yt)**2)),
                    delta_brier=float(np.mean((a-yt)**2-(b-yt)**2)),
                    repairs=by(ok&~old),harms=by(~ok&old),n_changes=int((ok!=old).sum()))
    fits=(basefit,actual,shuffled)
    obs=tuple(ba((p[mon]>prior)==yt) for p in fits)+tuple(float(np.mean((p[mon]-yt)**2)) for p in fits)
    exp={"H1":(53.596525441044086,53.39259626835941,53.64187837145911,.2488503089084098,.24895470958367583,.24887455715416248),
         "D1":(53.71477498047227,54.824851288830146,53.99567385687677,.25172024420272526,.2512674190515747,.25183959625919367)}[h]
    assert max(abs(u-v) for u,v in zip(obs,exp))<1e-8
    a=evaluate(neutral,basefit);b=evaluate(actual,neutral);c=evaluate(actual,basefit)
    for k in ("delta_ba","delta_brier"):assert abs(a[k]+b[k]-c[k])<1e-12
    print(json.dumps(dict(h=h,n=n,refit=a,at_inference=b,total=c,actual_vs_fixed_permuted=evaluate(actual,fixedperm),
        fixed_permuted_vs_neutral=evaluate(fixedperm,neutral)),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
