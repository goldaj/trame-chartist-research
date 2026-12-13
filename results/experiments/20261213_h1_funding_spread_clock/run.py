import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
def run(ref,btc_folder,eth_folder):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(f,allow_pickle=False) as z:t,y,p,q=[z[k] for k in ("t","y","prior","cut")]
    assert len(t)==43800 and (t%3600==0).all() and (np.diff(t)>0).all() and t.max()<1640995200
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
        gate=(close-3600-7200)*1000; last=gate//28800000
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
        return r
    net,fresh,late=map(fit,([0,1,2,3],[0,1,2,3,4],[0,1,2,3,5]))
    yt=y[mon]; n=len(yt); common=mask[mon]; prior=p[mon]
    def ba(ok,yy):return 50*(ok[yy].mean()+ok[~yy].mean())
    rng=np.random.default_rng(9417)
    ix=((rng.integers(0,n,(999,(n+671)//672))[:,:,None]+np.arange(672))%n).reshape(999,-1)[:,:n]
    def report(s,b):
        s,b=s[mon],b[mon]; ok=(s>prior)==yt; old=(b>prior)==yt
        diff=ok.astype(int)-old.astype(int); sample=yt[ix]; v=diff[ix]
        d=50*((sample*v).sum(1)/sample.sum(1)+((~sample)*v).sum(1)/(~sample).sum(1))
        def ct(a):return [int((a&(yt==k)).sum()) for k in (0,1)]
        return dict(ba=ba(ok,yt),common_ba=ba(ok[common],yt[common]),brier=float(np.mean((s-yt)**2)),
                    repairs=ct(ok&~old),harms=ct(~ok&old),ci=np.quantile(d,[.025,.975]).tolist())
    print(json.dumps(dict(n=n,common=int(common.sum()),train=int(tr.sum()),source=len(shared),monitor_editions=len(set(latest[mon&mask])),train_editions=len(set(latest[tr])),holes=int(np.sum(np.diff(t[mon])//3600-1)),
       base=report(q,q),profile=report(net,q),ordered=report(fresh,q),permuted=report(late,q),
       ordered_vs_profile=report(fresh,net),ordered_vs_permuted=report(fresh,late)),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
