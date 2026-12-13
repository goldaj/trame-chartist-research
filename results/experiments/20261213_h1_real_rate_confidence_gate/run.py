import json,sys,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from scipy.special import expit,logit
from scipy.optimize import minimize
H=3600;D=24*H
def date(x):return int(datetime.fromisoformat(x[:10]).replace(tzinfo=timezone.utc).timestamp())
PIN={2017:'a4379b97527ec15e8ca7fb62c8939b066ab7956cd9afa07a6458a2fa9c433e2d',2021:'ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'}
CHANGE=date('2021-12-06')
def series(root):
    R=[]
    for year,sha in PIN.items():
        b=(Path(root)/f'{year}.xml').read_bytes();assert hashlib.sha256(b).hexdigest()==sha
        T={}
        for e in ET.fromstring(b).findall('.//{*}properties'):
            d=e.find('{*}NEW_DATE').text;v=e.find('{*}TC_10YEAR')
            assert d.startswith(str(year))
            if v is not None and v.text:
                assert date(d) not in T
                T[date(d)]=round(float(v.text)*100)
        t=np.array(sorted(T));r=np.array([T[k] for k in t]);dr=np.r_[0,np.diff(r)]
        okay=np.r_[False,(np.diff(t)<=4*D)&~((t[:-1]<CHANGE)&(t[1:]>=CHANGE))]
        R.extend(zip(t,dr,okay))
    return np.array(R,int).T
def metrics(q,y,p,t,arms):
    pred=arms>p[:,None];L=(arms-y[:,None])**2
    good=pred==y[:,None]; w=np.where(y,50/y.sum(),50/(~y).sum())
    d=L-L[:,[0]];rng=np.random.default_rng(1213)
    z=t//(7*D); groups=[np.flatnonzero(z==k) for k in np.unique(z)];S=np.array([d[g].sum(axis=0) for g in groups]);N=np.array(list(map(len,groups)))
    I=rng.integers(0,len(N),(2000,len(N))); boots=S[I].sum(axis=1)/N[I].sum(axis=1)[:,None]
    return dict(n=len(t),blocks=len(N),ba=w@good,brier=L.mean(axis=0),brier_ci95=np.percentile(boots,[2.5,97.5],axis=0).T,flips=(pred!=pred[:,[0]]).sum(axis=0),
      repairs=np.count_nonzero(good&~good[:,[0]],axis=0),harms=np.count_nonzero(~good&good[:,[0]],axis=0))
def convert(v):return {k:x.tolist() if isinstance(x,np.ndarray) else x for k,x in v.items()}
def run(root,ref):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(ref) as f:t,y,p,q=[f[k] for k in ('t','y','prior','cut')]
    assert t.max()<date('2022-01-01')
    s,dr,ok=series(root);r=s+D+6*H;o=t-H
    assert np.searchsorted(r,r[10]-1,side='right')==10 and np.searchsorted(r,r[10],side='right')==11
    i=np.searchsorted(r,o,side='right')-1;j=np.clip(i,1,len(r)-1);k=j-1;age=o-r[j]
    valid=(i>=1)&(age>=0)&(age<4*D)&ok[j].astype(bool)&ok[k].astype(bool)&(s[j]-s[k]<=4*D)
    assert not valid[np.searchsorted(o,CHANGE+D+6*H)]
    year=np.array([datetime.fromtimestamp(int(v),timezone.utc).year for v in t])
    y=y.astype(bool);z=logit(q)-logit(p);cur=np.clip(dr[j]/10,-1,1);lag=np.clip(dr[k]/10,-1,1)
    X=[cur[:,None],(z*cur)[:,None],np.c_[cur,z*cur],(z*lag)[:,None],(z*np.minimum(abs(age/D-1),2))[:,None]]
    tr=(year==2017)&valid;mo=(year==2021)&valid
    coef=[];arms=[q];b=logit(q)
    for V in X:
        F=V[tr];Y=y[tr].astype(int);B=b[tr]
        def f(w):
            a=B+F@w
            return np.sum(np.logaddexp(0,a)-Y*a)+w@w,F.T@(expit(a)-Y)+2*w
        fit=minimize(f,np.zeros(F.shape[1]),method='L-BFGS-B',jac=True,options={'ftol':1e-14,'gtol':1e-8,'maxiter':200})
        assert fit.success
        coef.append(fit.x.tolist())
        u=q.copy();u[mo]=expit(b[mo]+V[mo]@fit.x);arms.append(u)
    A=np.column_stack(arms);out={}
    for l,m in [('H1',mo&(t<date('2021-07-01'))),('H2',mo&(t>=date('2021-07-01'))),('all',mo),('2021_fallback',year==2021)]:
        out[l]=convert(metrics(q[m],y[m],p[m],t[m],A[m]))
    print(json.dumps(dict(train=int(tr.sum()),train_editions=len(np.unique(s[j[tr]])),monitor_editions=len(np.unique(s[j[mo]])),coef=coef,
        order=['cut','shock','strength','fusion','lag_strength','age_strength'],out=out),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
