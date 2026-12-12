from pathlib import Path
from hashlib import sha256
from datetime import date
import numpy as np
import json,sys
from order_helper import ba,ci
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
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
    return ok,j,{'median':feat(0),'tail':feat(1),'iqr':feat(2),'lag':feat(2,5),'clock':np.c_[age,(o//DAY+3)%7>=5]}
def go(p19,p20):
    end,x=read('H1',Path('input'),H);z=end<END;end,x=end[z],x[z]
    assert sha256(end.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,x[:,3]);tv,v=daily(end-H,x[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1];base=encode(t,p,i,v)['additive']
    ab=[]
    for yr,pp,hh in [(2019,p19,H19),(2020,p20,H20)]:
        yr0=stamp(yr)
        mt=(yr0<=target)&(target<stamp(yr+1))
        model=fit(base[target<yr0-20*DAY],y[target<yr0-20*DAY]);q=predict(base[mt],model)
        a=target[mt]; yy=y[mt];o=a-DAY
        ok,j,x=source(o,pp,yr,hh)
        ab.append((a,yy,q,ok,j,x,model['prior']))
    t1,y1,q1,ok1,j1,x1,pr1=ab[0]
    t2,y2,q2,ok2,j2,x2,pr2=ab[1]
    tr=(t1<stamp('2019-06-11'))&ok1
    assert tr.sum()==147 and len(set(j1[tr]))==100
    v=1/np.bincount(j1[tr],minlength=250)[j1[tr]];v/=v.sum()
    print('admissible',sum(ok2),len(ok2),'editions',len(set(j2[ok2])))
    ref=(q2>pr2)==y2;arms={'TWIN':q2}
    for key in ('median','iqr'):
        x=x1[key];u=v@x[tr];sd=np.maximum(1,np.sqrt(v@((x[tr]-u)**2)));A=(x[tr]-u)/sd
        cov=A.T@(A*v[:,None]); P=np.linalg.inv(cov+.1*np.eye(2))
        b=np.linalg.solve(cov+.1*np.eye(2),A.T@((y1[tr]-q1[tr])*v))
        Z=(x2[key][ok2]-u)/sd
        z=q2.copy();z[ok2]=np.clip(q2[ok2]+.25*(Z@b),0,1);arms[key]=z
        for g,func in [('max',lambda p:abs(p).max(1)),('joint',lambda p:np.sqrt(np.einsum('ij,jk,ik->i',p,P,p)))]:
            k=func(A);h=func(Z);j=np.argsort(k)
            cutoff=k[j[np.searchsorted(np.cumsum(v[j]),.90,side='left')]]
            o=h<=cutoff
            out=q2.copy();out[np.flatnonzero(ok2)[o]]=z[np.flatnonzero(ok2)[o]]
            arms[key+'_'+g]=out
            print('active',key,g,float(cutoff),float(v@((k<=cutoff).astype(float))),int(sum(o)),int(sum((out>pr2)!=(q2>pr2))))
    m=t2<stamp('2020-07-01')
    for key,p in arms.items():
        hit=(p>pr2)==y2;z=hit.astype(int)-ref
        print(key,ba(y2,hit),ba(y2[m],hit[m]),ba(y2[~m],hit[~m]),np.mean((p-y2)**2),sum(z==1),sum(z==-1),ci(y2,z,t2))
if __name__=='__main__':go(*map(Path,sys.argv[1:]))
