from datetime import date,timedelta
from pathlib import Path
from statistics import median
from hashlib import sha256
from collections import Counter
import xml.etree.ElementTree as ET
import sys
import numpy as np
from research.token_grammar.wickchoir import read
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
def dsc(h,l,c):
    prior=np.maximum(h[:,:-1]-l[:,:-1],1e-12)
    z=np.clip(2*(c[:,1:]-l[:,:-1])/prior-1,-2,2)
    cur=np.clip(2*(c[:,1:]-l[:,1:])/np.maximum(h[:,1:]-l[:,1:],1e-12)-1,-2,2)
    inter=np.maximum(0,np.minimum(h[:,1:],h[:,:-1])-np.maximum(l[:,1:],l[:,:-1]))
    union=np.maximum(np.maximum(h[:,1:],h[:,:-1])-np.minimum(l[:,1:],l[:,:-1]),1e-12)
    return z*(1-inter/union),z,cur
def go():
    sample=np.full((2,7),1.)
    h=sample+.5;l=sample-.5;c=sample+.25
    h[1,-1]+=1;l[1,-1]+=1;c[1,-1]+=1
    a,b,w=dsc(h,l,c);assert w[0,-1]==w[1,-1] and a[0,-1]!=a[1,-1]
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t,y,q,pr=[n[k] for k in ('t','y','cut','prior')]
    assert np.all(t<stamp('2022'))
    ht,x=read('H1',Path('input'),3600)
    m=ht<stamp('2022'); ht,x=ht[m],x[m]
    assert sha256(ht.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    x=np.log(x[:,1:4])
    def at(origin):
        take=np.searchsorted(ht,origin)
        ij=take[:,None]-np.arange(6,-1,-1)
        ix=np.clip(ij,0,len(ht)-1)
        ok=np.all(ij==ix,1)&np.all(ht[ix]==origin[:,None]-3600*np.arange(6,-1,-1),1)
        y=[x[ix,j] for j in range(3)]
        return [np.c_[z[:,-1],z.mean(1)] for z in dsc(*y)],ok
    (a,c,w),ok1=at(t-3600)
    (lag,_,_),ok2=at(t-25*3600)
    ok=ok1&ok2
    ps={'CUT':q}
    for key,x in [('relation',a),('position',c),('same_bar',w),('lag_day',lag)]:
        out=q.copy()
        for yr in range(2018,2022):
            tr=(t<stamp(str(yr))-20*86400)&ok
            te=(t>=stamp(str(yr)))&(t<stamp(str(yr+1)))&ok
            mu=x[tr].mean(0);sd=np.maximum(1e-6,x[tr].std(0))
            z=(x[tr]-mu)/sd
            beta=np.linalg.solve(z.T@z/len(z)+.1*np.eye(2),z.T@(y[tr]-q[tr])/len(z))
            out[te]=np.clip(q[te]+.25*((x[te]-mu)/sd)@beta,0,1)
        ps[key]=out
    m=t>=stamp('2018'); assert m.sum()==35040
    print('covered',ok[m].sum(),'full',m.sum(),'contexts_distinct',np.any(a[m]!=w[m],1).sum())
    hits={k:(p[m]>=pr[m])==y[m] for k,p in ps.items()}
    for key,p in ps.items():
        h=hits[key];d=h.astype(int)-hits['CUT']
        print(key,ba(y[m],h),np.mean((p[m]-y[m])**2),int((d==1).sum()),int((d==-1).sum()),ci(y[m],d,t[m]))
        if key not in ('CUT','relation'):print('relation-minus-'+key,ci(y[m],hits['relation'].astype(int)-h,t[m]))
if __name__=='__main__':go()
