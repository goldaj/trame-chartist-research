from pathlib import Path
from hashlib import sha256
from datetime import date
import numpy as np
import json,sys
from order_helper import ba,ci
DAY=86400
H=3600
from calendar_input import session,HOL,D
def stamp(s):return int(np.datetime64(str(s),'s').astype(int))
def go(a):
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t,y,q,pr=[n[k] for k in ('t','y','cut','prior')]
    assert np.all(t<stamp('2022'))
    u=(t>=stamp('2019'))&(t<stamp('2020'))
    target,y,q,pr=t[u],y[u],q[u],pr[u];o=target-H;ref=(q>=pr)==y
    raw=a.read_bytes();assert sha256(raw).hexdigest()=='8ef5f77a6bcf145b83ffc3600beffc1f96ee7d3be17ce16d892a7bcb78926c60'
    data={date.fromisoformat(r['effectiveDate']):r for r in json.loads(raw)['refRates']}
    times=[];states=[]
    for d,r in sorted(data.items()):
        g=stamp(session(d,HOL)+D)
        row=[]
        for k in ('percentRate','percentPercentile99','percentPercentile25','percentPercentile75'):
            v=r[k];row.append(round(100*v) if v!='NA' else np.nan)
        times.append(g);states.append([row[0],row[1]-row[0],row[3]-row[2]])
    ti=np.array(times);a=np.array(states);j0=np.searchsorted(ti,o,side='right')-1;j=np.maximum(j0,6)
    age=(o-ti[j])/DAY
    ok=(j0>=6)&(age>=0)&(age<=5)&np.isfinite(a[j]).all(1)&np.isfinite(a[j-1]).all(1)&np.isfinite(a[j-5]).all(1)&np.isfinite(a[j-6]).all(1)
    tr=(target<stamp('2019-06-11'))&ok;m=target>=stamp('2019-07-01');te=m&ok
    v=1/np.bincount(j[tr],minlength=len(ti))[j[tr]];v/=v.sum()
    print('full, covered, training, unique train/eval',m.sum(),te.sum(),tr.sum(),len(set(j[tr])),len(set(j[te])))
    def feat(k,lag=0):
        z=j-lag
        return np.c_[a[z,k],a[z,k]-a[z-1,k]]
    robust=feat(2)
    past=a[j-1,2]
    now=a[j,2]
    hi=lambda v:v+1
    lo=lambda v:np.maximum(0,v-1)
    certain=(lo(now)>hi(past))|(hi(now)<lo(past))
    robust[:,1]=np.where(certain,robust[:,1],0)
    print('eval_raw_and_certain',sum((feat(2)[:,1]!=0)&te),sum(certain&te),'editions',len(set(j[te&certain])))
    arms={'CUT':q}
    for key,x in [('median',feat(0)),('tail',feat(1)),('iqr',feat(2)),('lag',feat(2,5)),('robust',robust),('clock',np.c_[age,(o//DAY+3)%7>=5])]:
        u=v@x[tr];sd=np.maximum(1,np.sqrt(v@((x[tr]-u)**2)));A=(x[tr]-u)/sd
        b=np.linalg.solve(A.T@(A*v[:,None])+.1*np.eye(2),A.T@((y[tr]-q[tr])*v))
        z=q.copy();z[te]=np.clip(q[te]+.25*((x[te]-u)/sd)@b,0,1);arms[key]=z
    no9=m&~((target>=stamp('2019-09-01'))&(target<stamp('2019-10-01')))
    for key,p in arms.items():
        hit=(p>=pr)==y;z=hit.astype(int)-ref
        print(key,ba(y[m],hit[m]),ba(y[no9],hit[no9]),np.mean((p[m]-y[m])**2),sum(z[m]==1),sum(z[m]==-1),ci(y[m],z[m],target[m]))
if __name__=='__main__':go(Path(sys.argv[1]))
