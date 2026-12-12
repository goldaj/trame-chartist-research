import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
from twin_input import fit,predict

H=3600
TRAIN_END=1483228800
def utc(s):return int(np.datetime64(s,'s').astype(int))
def correction(f,y,mask):
    scl=StandardScaler().fit(f[mask])
    lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scl.transform(f[mask]),y[mask])
    return np.clip(lr.decision_function(scl.transform(f))-lr.intercept_[0],-1,1)*.25
def summary(y,p,prior):
    hit=(p>prior)==y
    return dict(BA=float((hit[y].mean()+hit[~y].mean())/2),Brier=float(np.mean((p-y)**2)))
if __name__=='__main__':
    check_midnight(1577836800)
    end,a=read('H1',Path('input'),H);k=np.searchsorted(end,END)
    end,a=end[:k],a[:k]
    pin=sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4])
    np.testing.assert_array_equal(t,tv)
    i=cohort(t);origin=t[i];target=t[i+1];y=p[i+1,-1]>p[i,-1]
    np.testing.assert_array_equal(origin+DAY,target)
    np.testing.assert_array_equal(origin-DAY,t[i-1])
    f=np.log(p[i,-1]/p[i-1,-1]).reshape(-1,1)
    full=encode(t,p,i,v)['additive']
    mon=target>=TRAIN_END
    assert target.max()<END
    q=np.full(len(y),np.nan);prior=q.copy()
    for yr in range(2017,2022):
        s,e=utc(str(yr)),utc(str(yr+1))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        model=fit(full[tr],y[tr])
        q[va]=predict(full[va],model);prior[va]=model['prior']
    assert mon.sum()==1826 and np.isfinite(q[mon]).all()
    fixed=expit(logit(q)+correction(f,y,target<TRAIN_END))
    rolling=np.full(len(y),np.nan)
    cut=[f'{yr}-{m}-01' for yr in range(2016,2022) for m in ['01','07'] if yr>2016 or m=='07']+['2022-01-01']
    semesters={}
    for ss,ee in zip(cut,cut[1:]):
        s,e=utc(ss),utc(ee)
        va=(origin>=s)&(origin<e)&mon
        src=np.flatnonzero(target<s)[-179:]
        assert len(src)==179 and target[src].max()<min(origin[va])
        bump=correction(f,y,src)
        rolling[va]=expit(logit(q[va])+bump[va])
        semesters[ss]={'n':int(va.sum())}
        if np.unique(y[va]).size==2:
            semesters[ss].update({k:summary(y[va],val[va],prior[va])['BA'] for k,val in [('TWIN',q),('rolling',rolling),('fixed',fixed)]})
    assert np.isfinite(rolling[mon]).all()
    result={}
    for nm,va in [('all',mon),('pre2021',mon&(origin<utc('2021'))),('2021H2',mon&(origin>=utc('2021-07-01')))]:
        ys=y[va];pred=np.array([q[va],rolling[va],fixed[va]]);pr=prior[va]
        allhit=(pred>pr)==ys;base=allhit[0]
        rows={}
        _,g=np.unique(origin[va].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
        den=np.stack([np.bincount(g,weights=~ys),np.bincount(g,weights=ys)],1)
        ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
        ds=den[ix].sum(1); ok=(ds>0).all(1)
        for label,pv,h in zip(('TWIN','rolling','fixed'),pred,allhit):
            d=h.astype(int)-base.astype(int)
            delta=np.stack([np.bincount(g,weights=d*~ys),np.bincount(g,weights=d*ys)],1)
            boot=(delta[ix[ok]].sum(1)/ds[ok]).mean(1)
            rows[label]=dict(**summary(ys,pv,pr),fixes=int((~base&h).sum()),harms=int((base&~h).sum()),
                            CI=np.quantile(boot,[.025,.975]).tolist(),n=int(va.sum()))
        result[nm]=rows
    assert abs(result['all']['TWIN']['BA']-.5452056249238235)<1e-12
    print(json.dumps(dict(metrics=result,semesters=semesters,sha256=pin),sort_keys=True))
