import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from ord_input import H,START,END,read,parse
from ord_valid import stream,estimate
from tech_input import paired
from research.token_grammar import triscope as tr

def states(t,c,o,mode,h):
    if mode in ('disjoint','clock'):
        events=[(s,n) for s,n,status in stream(t,c,mode,h) if status!='censor']
    else:
        events=[(s,n) for s,n,status in parse(t,c,mode)]
    ts=np.array([e[0] for e in events])
    z=[]
    for stamp,n in events:
        k=np.searchsorted(t,stamp)
        a=c[k-n+1:k+1];m,M=float(a.min()),float(a.max())
        loc=(2*a[-1]-M-m)/(M-m) if M>m else 0
        z.append([n,np.log(a[-1]/a[0]),np.log(M/m),np.sign(np.diff(a)).mean(),loc])
    k=np.maximum(np.searchsorted(ts,o,side='right')-1,0)
    ix=np.minimum(np.searchsorted(t,o),len(t)-1)
    j=np.searchsorted(t,ts[k])
    age=(o-ts[k])//H
    keep=(age>=0)&(age<=10)&(t[ix]==o)&(ix-j==age)
    return np.c_[age,np.array(z)[k]],keep

def panel(t,c,o,h):
    r=[states(t,c,o,m,h) for m in ['disjoint','shared','clock','fixed']]
    return [f for f,k in r],np.logical_and.reduce([k for f,k in r])

def rename(m):
    m['scores']=dict(zip(['CUT','disjoint','shared','duration','fixed'],m['scores'].values()))
    m['bands']=m['bands'][:4]
    return m

if __name__=='__main__':
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    c=a[:,3]
    i=np.searchsorted(t,START)
    h,risk,_=estimate(stream(t[:i],c[:i],'disjoint'))
    assert risk.tolist()==[0,5542,5542,5542,5541,5541,5541,4232,2827,1999,1540]
    valid=np.diff(t[:i])==H
    F,keep=panel(t[:i],c[:i],t[:i-1][valid],h)
    ytr=(c[1:i]>c[:i-1])[valid][keep]
    d,ref=tr.hourly(Path('.'),54)
    assert ref=='b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381'
    end,y,prior,q=(d[k] for k in ('t','y','prior','cut'))
    assert len(y)==43800 and y.dtype==bool and end.max()<END
    k=np.searchsorted(t,end)
    assert np.array_equal(t[k-1],end-H) and np.array_equal(t[k],end)
    assert np.array_equal(c[k]>c[k-1],y)
    G,ok=panel(t[i:],c[i:],end-H,h)
    m=len(end)//2
    P,mask=panel(t[i:k[m]],c[i:k[m]],end[:m]-H,h)
    np.testing.assert_array_equal(mask,ok[:m])
    for subset,full in zip(P,G):np.testing.assert_array_equal(subset[mask],full[:m][mask])
    preds=[q]
    for f,g in zip(F,G):
        train=f[keep];sc=StandardScaler().fit(train)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(train),ytr)
        v=q.copy()
        bump=np.clip(lr.decision_function(sc.transform(g[ok]))-lr.intercept_[0],-1,1)*.25
        v[ok]=expit(logit(q[ok])+bump)
        assert np.array_equal(v[~ok],q[~ok]);preds.append(v)
    # paired's five alternative slots are generalized by repeating the fixed arm in its extra slot.
    preds.append(preds[-1])
    def metrics(keep):
        table=paired(end[keep],y[keep],prior[keep],[v[keep] for v in preds])
        # Preserve arm insertion order; drop the repeated sixth slot.
        table['scores']=dict(zip(['CUT','disjoint','shared','duration','fixed'],list(table['scores'].values())[:5]))
        table['bands']=table['bands'][:4]
        return table
    print(json.dumps(dict(ntrain=len(ytr),all=metrics(np.ones(len(y),bool)),matched=metrics(ok)),sort_keys=True))
