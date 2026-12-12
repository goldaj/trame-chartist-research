from pathlib import Path
from hashlib import sha256
import sys
import numpy as np
from h1 import stamp, ba, ci
from world_rate_rank import get
def go(p):
    n=get(p/'nominal.xml','BC_','879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef')
    r=get(p/'real.xml','TC_','ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004')
    d=sorted(n.keys()&r.keys());assert len(d)==251
    dd=np.array(d[1:])
    a=np.diff([n[u] for u in d],axis=0);b=np.diff([r[u] for u in d],axis=0)
    x=np.c_[a,b,a-b];assert np.array_equal(x[:,:3],x[:,3:6]+x[:,6:])
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as aa:t,y,q,pr=[aa[k] for k in ('t','y','cut','prior')]
    assert np.all(t<stamp('2022'))
    o=t-3600
    avail=np.array([stamp(v)+30*3600 for v in dd]);idx=np.searchsorted(avail,o,side='right')-1
    k=np.maximum(idx,0)
    ok=(idx>=0)&(dd[k]!='2021-12-06')&(o-avail[k]<=96*3600)
    tr=(t>=stamp('2021'))&(t<stamp('2021-06-11'))&ok
    m=(t>=stamp('2021-07-01'))&(t<stamp('2022'));te=m&ok
    w=1/np.bincount(k[tr],minlength=len(dd))[k[tr]];w/=w.sum()
    print('full, admissible train, admissible eval, editions train, editions eval',m.sum(),tr.sum(),te.sum(),len(set(k[tr])),len(set(k[te])))
    ref=(q[m]>=pr[m])==y[m];ps={'CUT':q}
    for v,z in [('NR',x[:,:6]),('RB',x[:,3:]),('NRB',x)]:
        T=z[k[tr]];E=z[k[te]];mean=w@T;T=T-mean;E=E-mean
        cov=T.T@(T*w[:,None])
        e,u=np.linalg.eigh(cov);use=e>(e.max()*1e-10)
        assert use.sum()==6
        for geo,P in [('diag',np.diag(1/np.sqrt(np.maximum(np.diag(cov),1)))),('white',u[:,use]/np.sqrt(e[use]))]:
            A=T@P;B=E@P
            beta=np.linalg.solve(A.T@(A*w[:,None])+.1*np.eye(A.shape[1]),A.T@((y[tr]-q[tr])*w))
            out=q.copy();out[te]=np.clip(q[te]+.25*(B@beta),0,1)
            ps[v+geo]=out
    for v in ['RBwhite','NRBwhite']:
        md=np.max(abs(ps[v]-ps['NRwhite']));print('white max delta',v,md)
        assert md<1e-10 and np.array_equal(ps[v]>=pr,ps['NRwhite']>=pr)
    for v,a in ps.items():
        p=a[m];hit=(p>=pr[m])==y[m];d=hit.astype(int)-ref
        print(v,ba(y[m],hit),np.mean((p-y[m])**2),int((d==1).sum()),int((d==-1).sum()),ci(y[m],d,t[m]))
    for v in ['RBdiag','NRBdiag']:
        print('diag decisions differing vs NR',v,int(((ps[v][m]>=pr[m])!=(ps['NRdiag'][m]>=pr[m])).sum()))
if __name__=='__main__':go(Path(sys.argv[1]))
