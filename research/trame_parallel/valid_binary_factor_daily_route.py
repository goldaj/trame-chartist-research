"""Audit the daily binary factor counting router against TWIN and paired controls, without fitting."""
from pathlib import Path
from hashlib import sha256
import json,sys,numpy as np
from research.token_grammar import binary_factor_balance_d1_1069 as m
def audit(path):
    with np.load(path,allow_pickle=False) as x:
        t,y,p=x["t"],x["y"],x["prior"]
        assert len(t)==1826 and t[0]==1483228800 and t[-1]<1640995200 and np.all(np.diff(t)==86400)
        year=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
        month=t.astype('datetime64[s]').astype('datetime64[M]').astype(int);month-=month.min()
        assert len(set(month))==60
        pos=np.bincount(month,weights=y);neg=np.bincount(month,weights=~y)
        draws=np.random.default_rng(1069).multinomial(60,np.full(60,1/60),size=40000)
        npos=draws@pos;nneg=draws@neg
        assert np.min(npos)>0 and np.min(nneg)>0
        ht,hx=m.read("H1",Path("input"),m.tr.H1)
        _,complete,active=m.make(ht,hx,t-2*m.tr.DAY)
        assert complete.all() and int(active.sum())==499
        arms=sorted(set(x.files)-{"t","y","prior","base"})
        def pair(candidate,control):
            a=x[candidate]>p;b=x[control]>p;ac=a==y;bc=b==y
            gain=ac.astype(int)-bc.astype(int)
            cp=np.bincount(month,weights=gain*y);cn=np.bincount(month,weights=gain*~y)
            dist=.5*((draws@cp)/npos+(draws@cn)/nneg)
            def vals(mask):
                yp=mask&y;yn=mask&~y
                ba=lambda z:float(.5*(z[yp].mean()+z[yn].mean()))
                return dict(n=int(mask.sum()),repaired=int((mask&(gain==1)).sum()),created=int((mask&(gain==-1)).sum()),ba=ba(ac),reference=ba(bc),delta=ba(ac)-ba(bc))
            return dict(all=vals(np.ones(len(t),bool)),by_year={str(k):vals(year==k) for k in range(2017,2022)},leave_out={str(k):vals(year!=k) for k in range(2017,2022)},
                       local={s:vals(z) for s,z in [("closed",active),("open",~active)]},
                       ci95=np.quantile(dist,[.025,.975]).tolist(),lower_one_sided=float(np.quantile(dist,.05)),
                       lower_bonferroni=float(np.quantile(dist,.05/len(arms))),brier_delta=float(np.mean((x[candidate]-y)**2-(x[control]-y)**2)))
        assert np.array_equal(x["route_best_only"][~active],x["base"][~active])
        out={a:pair("route_best_only",a) for a in ["base","route_masked","route_histogram","route_duration","route_front"]}
        assert abs(out["base"]["all"]["ba"]-.547833332729956)<1e-14
        return dict(n=len(t),source_sha256=sha256(path.read_bytes()).hexdigest(),arms=len(arms),replications=len(draws),seed=1069,results=out)
if __name__=="__main__":
    path=Path(f"experiments-local/binary_factor_balance_d1_1069/{sys.argv[1]}/private_predictions.npz")
    print(json.dumps(audit(path),indent=2,sort_keys=True))



