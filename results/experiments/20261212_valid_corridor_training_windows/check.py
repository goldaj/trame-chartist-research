import runpy,contextlib,io,json,sys
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        a=runpy.run_path(sys.argv[1],run_name='__main__')
    y,t,target,prior=a['y'],a['t'],a['target'],a['prior'];H=a['H']
    j=a['j'];f=a['f'][:,:3];ret=a['x']
    assert len(target)==43800 and target.max()<a['END']
    all_ok=np.isfinite(f[:-1]).all(1)&(np.diff(t)==H)
    mon=f[j-1];g=np.isfinite(mon).all(1)
    yt=ret[1:]>ret[:-1]
    CUT=a['out'][0];fixed=a['out'][2]
    arms=[CUT,fixed,CUT.copy(),CUT.copy()];folds={}
    for year in range(2017,2022):
        s=int(np.datetime64(str(year),'s').astype(int));e=int(np.datetime64(str(year+1),'s').astype(int))
        valid=(target>=s)&(target<e)
        counts=[]
        for k,lb in enumerate((0,s-365*24*H),2):
            picked=(t[1:]>=lb)&(t[1:]<s-24*H)&all_ok
            assert np.max(t[1:][picked])<min(target[valid])-H
            X=f[:-1][picked];sc=StandardScaler().fit(X)
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(X),yt[picked])
            use=valid&g
            bump=np.clip(lr.decision_function(sc.transform(mon[use]))-lr.intercept_[0],-1,1)*.25
            arms[k][use]=expit(logit(CUT[use])+bump)
            counts.append(int(picked.sum()))
        folds[year]=dict(counts=counts)
    hit=(np.asarray(arms)>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    assert abs(w@hit[1]-.5550810291797323)<1e-12
    split=target.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    labels=('CUT','fixed','expanding','year365')
    for year,row in folds.items():
        v=split==year;z=y[v]
        row.update(BA={k:float((h[v][z].mean()+h[v][~z].mean())/2) for k,h in zip(labels,hit)})
    result={k:{'BA':float(w@g),'Brier':float(np.mean((p-y)**2)),
               'fixes':int((~hit[0]&g).sum()),'harms':int((hit[0]&~g).sum())}
            for k,p,g in zip(labels,arms,hit)}
    print(json.dumps(dict(metrics=result,ci=a['boot'](target,y,hit),folds=folds,n=len(y),btc_sha256=a['BTC_SHA'],cut_sha256=a['CUT_SHA']),sort_keys=True))
