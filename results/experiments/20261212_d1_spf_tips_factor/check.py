from datetime import date,timedelta
from pathlib import Path
from statistics import median
from hashlib import sha256
from collections import Counter
import xml.etree.ElementTree as ET
import sys
import numpy as np
from twin_input import DAY,H,END,read,daily,cohort,encode,fit,predict
BREAK=date(2021,12,6)
SPF=[('2020-11-17',212,190),('2021-02-13',220,203),('2021-05-15',230,210),('2021-08-14',244,220),('2021-11-16',255,230)]
def sgn(x):return int(x>0)-int(x<0)
def xml(p,k):
    b=p.read_bytes()
    print(p.name,sha256(b).hexdigest())
    rows={}
    for entry in ET.fromstring(b).iter('{http://www.w3.org/2005/Atom}entry'):
        props=next(e for e in entry.iter() if e.tag.endswith('}properties'))
        attrs={e.tag.split('}')[-1]:e.text for e in props}
        d=date.fromisoformat(attrs['NEW_DATE'][:10])
        assert d.year==2021 and d not in rows
        if attrs.get(k) is not None:rows[d]=round(100*float(attrs[k]))
    return rows

def stamp(s):return int(np.datetime64(s,'s').astype(int))
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()]
                for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))
def go(p):
    for f,h in [('nominal.xml','879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef'),
                ('real.xml','ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004')]:
        assert sha256((p/f).read_bytes()).hexdigest()==h
    n=xml(p/'nominal.xml','BC_10YEAR');r=xml(p/'real.xml','TC_10YEAR')
    days=sorted(n.keys()&r.keys()); assert len(days)==251
    dated=np.array([stamp(d.isoformat())+30*3600 for d in days])
    rate=np.array([[n[d],r[d],n[d]-r[d]] for d in days])
    pub=np.array([stamp(row[0]) for row in SPF])
    val=np.array([row[1] for row in SPF])
    immediate=rate[:,0]-val[np.searchsorted(pub,dated,side='right')-1]
    ht,h=read('H1',Path('input'),H);n=np.searchsorted(ht,END);ht,h=ht[:n],h[:n]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    td,p=daily(ht-H,h[:,3]);tv,v=daily(ht-H,h[:,4]);np.testing.assert_equal(td,tv)
    i=cohort(td);t=td[i+1];o=td[i];assert np.all(t-o==DAY)
    y=p[i+1,-1]>p[i,-1]; x=encode(td,p,i,v)['additive']
    q=np.full(len(y),np.nan);pr=np.full(len(y),np.nan)
    for yr in range(2017,2022):
        te=(t>=stamp(str(yr)))&(t<stamp(str(yr+1)))
        tr=t<stamp(str(yr))-20*DAY
        model=fit(x[tr],y[tr]);q[te]=predict(x[te],model);pr[te]=model['prior']
    full=np.isfinite(q)
    assert full.sum()==1826 and round(ba(y[full],(q[full]>pr[full])==y[full]),3)==54.521
    assert np.all(t<stamp('2022'))
    k=np.searchsorted(dated,o,side='right')-1
    k0=np.maximum(k,1)
    age=(o-dated[k0])/3600
    broken=np.array([a<BREAK<=b for a,b in zip(days[:-1],days[1:])])
    ok=(k>=1)&(age>=0)&(age<=96)&~broken[k0-1]
    tr=(t>=stamp('2021'))&(t<stamp('2021-06-11'))&ok
    m=(t>=stamp('2021-07-01'))&(t<stamp('2022'));te=m&ok
    weights=1/np.bincount(k[tr],minlength=len(days))[k[tr]]
    weights/=weights.sum()
    print('full_covered_train_eval_editions',m.sum(),te.sum(),tr.sum(),len(set(k[te])),len(set(k[tr])))
    pred=q[m]>pr[m]; ref=pred==y[m]
    iv=val[np.maximum(0,np.searchsorted(pub,o,side='right')-1)]
    xr=[np.c_[rate[k0,j],rate[k0,j]-rate[k0-1,j]] for j in range(3)]
    xp=np.c_[rate[k0,0]-iv,immediate[k0]-immediate[k0-1]]
    assert np.all(pub[np.searchsorted(pub,o[ok],side='right')-1]<=o[ok])
    day=np.array([d.weekday() for d in days])[k0]
    ps={'TWIN':q}
    for key,x in zip(('nominal','TIPS','compensation','SPF','clock'),[*xr,xp,np.c_[age,day]]):
        x1=x[tr]; mu=weights@x1
        z=x1-mu;sd=np.maximum(1,np.sqrt(weights@(z*z)));z/=sd
        coeff=np.linalg.solve(z.T@(z*weights[:,None])+.1*np.eye(2),z.T@((y[tr]-q[tr])*weights))
        out=q.copy();out[te]=np.clip(q[te]+.25*((x[te]-mu)/sd)@coeff,0,1)
        ps[key]=out
    for key,p in ps.items():
        guess=p[m]>pr[m];hit=guess==y[m];d=hit.astype(int)-ref
        print(key,ba(y[m],hit),np.mean((p[m]-y[m])**2),int((d==1).sum()),int((d==-1).sum()),ci(y[m],d,t[m]))
    print('nominal_SPF_decision_disagreement',int(((ps['nominal'][m]>pr[m])!=(ps['SPF'][m]>pr[m])).sum()))
if __name__=='__main__':go(Path(sys.argv[1]))
