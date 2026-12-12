from pathlib import Path
from hashlib import sha256
from datetime import date
import numpy as np
import json,sys
from order_helper import ba,ci
DAY=86400
H=3600
from cal19 import session,HOL as H19,D
from cal20 import HOL as H20
def stamp(s):return int(np.datetime64(str(s),'s').astype(int))
def source(o,a,yr,hol):
    raw=a.read_bytes()
    hs={2019:'8ef5f77a6bcf145b83ffc3600beffc1f96ee7d3be17ce16d892a7bcb78926c60',
        2020:'6303924b8ba2eb14fb35c84586cc7ccfa9b62227307f145492902ccdcd86f1d5'}
    assert sha256(raw).hexdigest()==hs[yr]
    data={date.fromisoformat(r['effectiveDate']):r for r in json.loads(raw)['refRates']}
    times=[];states=[]
    for d,r in sorted(data.items()):
        g=stamp(session(d,hol)+D)
        row=[]
        for k in ('percentRate','percentPercentile99','percentPercentile25','percentPercentile75'):
            v=r[k];row.append(round(100*v) if v!='NA' else np.nan)
        times.append(g);states.append([row[0],row[1]-row[0],row[3]-row[2]])
    ti=np.array(times);a=np.array(states);j0=np.searchsorted(ti,o,side='right')-1;j=np.maximum(j0,6)
    age=(o-ti[j])/DAY
    ok=(j0>=6)&(age>=0)&(age<=5)&np.isfinite(a[j]).all(1)&np.isfinite(a[j-1]).all(1)&np.isfinite(a[j-5]).all(1)&np.isfinite(a[j-6]).all(1)
    def feat(k,lag=0):
        z=j-lag
        return np.c_[a[z,k],a[z,k]-a[z-1,k]]
    robust=feat(2)
    lo=lambda x:np.maximum(0,x-1)
    hi=lambda x:x+1
    certain=(lo(a[j,2])>hi(a[j-1,2]))|(hi(a[j,2])<lo(a[j-1,2]))
    robust[:,1]=np.where(certain,robust[:,1],0)
    return ok,j,{'robust':robust,'median':feat(0),'tail':feat(1),'iqr':feat(2),'lag':feat(2,5),'clock':np.c_[age,(o//DAY+3)%7>=5]}
def go(p19,p20):
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:target,y,qs,ps=[n[k] for k in ('t','y','cut','prior')]
    assert np.all(target<stamp('2022'))
    ab=[]
    for yr,pp,hh in [(2019,p19,H19),(2020,p20,H20)]:
        yr0=stamp(yr)
        mt=(yr0<=target)&(target<stamp(yr+1))
        q=qs[mt];pp0=ps[mt]
        a=target[mt]; yy=y[mt];o=a-H
        ok,j,x=source(o,pp,yr,hh)
        ab.append((a,yy,q,ok,j,x,pp0))
    t1,y1,q1,ok1,j1,x1,pr1=ab[0]
    t2,y2,q2,ok2,j2,x2,pr2=ab[1]
    tr=(t1<stamp('2019-06-11'))&ok1
    assert tr.sum()==3551 and len(set(j1[tr]))==100
    v=1/np.bincount(j1[tr],minlength=250)[j1[tr]];v/=v.sum()
    print('admissible',sum(ok2),len(ok2),'editions',len(set(j2[ok2])))
    ref=(q2>=pr2)==y2;arms={'CUT':q2}
    for key,x in x1.items():
        u=v@x[tr];sd=np.maximum(1,np.sqrt(v@((x[tr]-u)**2)));A=(x[tr]-u)/sd
        b=np.linalg.solve(A.T@(A*v[:,None])+.1*np.eye(2),A.T@((y1[tr]-q1[tr])*v))
        z=q2.copy();z[ok2]=np.clip(q2[ok2]+.25*((x2[key][ok2]-u)/sd)@b,0,1);arms[key]=z
        if key=='median':print('median 0 or 1',sum((z[ok2]==0)|(z[ok2]==1)),'normalized over 3',sum(np.max(abs((x2[key][ok2]-u)/sd),axis=1)>3))
    alt=(arms['iqr']>=pr2)==y2
    delta=alt.astype(int)-ref
    apos=delta>0;aneg=delta<0
    assert (delta[~ok2]==0).all()
    g=t2.astype('datetime64[s]').astype('datetime64[M]')
    print('positive, negative, overlap, all editions',len(set(j2[apos])),len(set(j2[aneg])),len(set(j2[apos])&set(j2[aneg])),len(set(j2[apos|aneg])))
    print('class',sum(apos&~y2),sum(aneg&~y2),sum(apos&y2),sum(aneg&y2))
    print('per affected month',[(str(i),int(sum(apos&(g==i))),int(sum(aneg&(g==i)))) for i in np.unique(g[delta!=0])])
    def sensitivity(z):
        d=[]
        for i in np.unique(z):
            k=z!=i;d.append(ba(y2[k],alt[k])-ba(y2[k],ref[k]))
        return min(d),max(d)
    eid=np.where(ok2,j2,-1)
    print('leave edition months',sensitivity(eid),sensitivity(g))
    b=np.array([[sum((g==i)&y2),sum((g==i)&~y2),sum(delta[(g==i)&y2]),sum(delta[(g==i)&~y2])] for i in np.unique(g)])
    v=b[np.random.default_rng(20261212).integers(len(b),size=(2000,len(b)))].sum(1)
    ss=50*(v[:,2]/v[:,0]+v[:,3]/v[:,1])
    print('lower corrected 0.05/6',np.quantile(ss,.05/6),'ordinary lower',np.quantile(ss,.05))
if __name__=='__main__':go(*map(Path,sys.argv[1:]))
