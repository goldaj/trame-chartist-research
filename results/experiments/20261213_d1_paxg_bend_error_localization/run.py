import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit,logit
def run(ref,folder):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as z:t,y,p,q=[z[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and (t%86400==0).all() and (np.diff(t)==86400).all() and t.max()<1640995200
    month=np.arange(np.datetime64("2020-09"),np.datetime64("2022-01"),dtype="datetime64[M]")
    ticks={}; seen=set(); excluded=0;bad_clock=0
    for m in month:
        file=Path(folder)/f"PAXGUSDT-1h-{m}.zip"
        raw=file.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==Path(str(file)+".CHECKSUM").read_text().split()[0].lower()
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            names=z.namelist();assert len(names)==1
            r=csv.reader(io.StringIO(z.read(names[0]).decode()))
            for row in r:
                a=int(row[0]); b=int(row[6])+1; c=float(row[4])
                assert a%3600000==0 and b//1000<=1640995200 and np.isfinite(c) and c>0
                if b-a!=3600000:bad_clock+=1;continue
                end=b//1000; assert end not in seen; seen.add(end)
                if int(row[8])==0:excluded+=1;continue
                ticks[end]=np.log(c)
    def path(end):
        arr=[ticks.get(end-3600*j) for j in range(24,-1,-1)]
        if any(s is None for s in arr):return None
        a=np.array(arr);line=np.linspace(a[0],a[-1],len(a))
        return (a[-1]-a[0],float((a[1:-1]-line[1:-1]).mean()))
    x=np.zeros((len(t),4));mask=np.zeros(len(t),bool)
    off=logit(np.clip(q,1e-8,1-1e-8))
    x[:,0]=off-logit(np.clip(p,1e-8,1-1e-8))
    for i,close in enumerate(t):
        available=close-90000
        a=path(available);b=path(available-86400)
        if a is None or b is None:continue
        x[i,1:]=[a[0],a[1],b[1]];mask[i]=True
    ts=lambda d:np.datetime64(d,"s").astype(int)
    mon=(t>=ts("2021-07-01"))&(t<ts("2022-01-01"));tr=mask&(t>=ts("2020-09-01"))&(t<ts("2021-07-01"))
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
    net,fresh,late=map(fit,([0,1],[0,1,2],[0,1,3]))
    yt=y[mon]; n=len(yt); common=mask[mon]; prior=p[mon]
    def ba(ok,yy):return 50*(ok[yy].mean()+ok[~yy].mean())
    rng=np.random.default_rng(9417)
    ix=((rng.integers(0,n,(999,(n+27)//28))[:,:,None]+np.arange(28))%n).reshape(999,-1)[:,:n]
    def report(s,b):
        s,b=s[mon],b[mon]; ok=(s>prior)==yt; old=(b>prior)==yt
        diff=ok.astype(int)-old.astype(int); sample=yt[ix]; v=diff[ix]
        d=50*((sample*v).sum(1)/sample.sum(1)+((~sample)*v).sum(1)/(~sample).sum(1))
        def ct(a):return [int((a&(yt==k)).sum()) for k in (0,1)]
        return dict(ba=ba(ok,yt),common_ba=ba(ok[common],yt[common]),brier=float(np.mean((s-yt)**2)),
                    repairs=ct(ok&~old),harms=ct(~ok&old),ci=np.quantile(d,[.025,.975]).tolist())
    print(json.dumps(dict(n=n,common=int(common.sum()),train=int(tr.sum()),source=len(seen),excluded=excluded,bad_clock=bad_clock,
       base=report(q,q),net=report(net,q),fresh=report(fresh,q),stale=report(late,q),
       fresh_vs_net=report(fresh,net),fresh_vs_stale=report(fresh,late)),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
