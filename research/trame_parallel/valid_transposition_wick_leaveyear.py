"""Audit the post-hoc D1 wick control across years and all recorded arms."""
from pathlib import Path
from hashlib import sha256
import json,sys,numpy as np

def audit(path):
    with np.load(path,allow_pickle=False) as x:
        t,y,p=x['t'],x['y'],x['prior']
        assert len(t)==1826 and t[0]==1483228800 and t[-1]<1640995200 and np.all(np.diff(t)==86400)
        year=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
        assert np.array_equal(np.unique(year),np.arange(2017,2022))
        m=t.astype('datetime64[s]').astype('datetime64[M]').astype(int)
        m-=m.min();assert len(set(m))==60
        pos=np.bincount(m,weights=y,minlength=60);neg=np.bincount(m,weights=~y,minlength=60)
        draws=np.random.default_rng(1048).multinomial(60,np.full(60,1/60),size=40000)
        npos=draws@pos;nneg=draws@neg
        assert (npos>0).all() and (nneg>0).all()
        ref=x['base']>p;correct=ref==y
        keys=sorted(set(x.files)-{'t','y','prior','base'})
        results={}
        for arm in keys:
            a=x[arm]>p;ac=a==y
            gain=ac.astype(int)-correct.astype(int)
            cp=np.bincount(m,weights=gain*y,minlength=60);cn=np.bincount(m,weights=gain*~y,minlength=60)
            dist=.5*((draws@cp)/npos+(draws@cn)/nneg)
            def vals(mask):
                yp=mask&y;yn=mask&~y
                ba=lambda z:float(.5*(z[yp].mean()+z[yn].mean()))
                return dict(n=int(mask.sum()),repaired=int((mask&(gain==1)).sum()),created=int((mask&(gain==-1)).sum()),ba=ba(ac),reference=ba(correct),delta=ba(ac)-ba(correct))
            results[arm]=dict(all=vals(np.ones(len(t),bool)),by_year={str(k):vals(year==k) for k in range(2017,2022)},leave_out={str(k):vals(year!=k) for k in range(2017,2022)},
                ci95=np.quantile(dist,[.025,.975]).tolist(),lower_one_sided=float(np.quantile(dist,.05)),
                lower_bonferroni=float(np.quantile(dist,.05/len(keys))),p_bootstrap_nonpositive=float(np.mean(dist<=0)),
                brier_delta=float(np.mean((x[arm]-y)**2-(x['base']-y)**2)))
        assert abs(results['wick_short']['all']['ba']-.5570734515228637)<1e-14
        return dict(n=len(t),source_sha256=sha256(path.read_bytes()).hexdigest(),arms=len(keys),replications=len(draws),seed=1048,results=results)
if __name__=="__main__":
    path=Path(f"experiments-local/disjoint_permutation_d1_1048/{sys.argv[1]}/private_predictions.npz")
    print(json.dumps(audit(path),indent=2,sort_keys=True))
