from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci
H=3600;D=24*H
def year(v):return int(np.datetime64(str(v),'s').astype(int))
def encode(t,q,p):
    x=q-p;j=np.arange(len(t));a=np.maximum(j[:,None]-np.arange(29),0)
    yr=t.astype('datetime64[s]').astype('datetime64[Y]')
    ok=(j>=28)&(t[a]==t[:,None]-np.arange(29)*H).all(1)&(yr[a]==yr[:,None]).all(1)&(p[a]==p[:,None]).all(1)
    assert np.all(t[a[ok]]<=t[ok,None])
    dx=x-np.median(x[a[:,1:5]],axis=1)
    aa=x-np.median(x[a[:,3:5]],axis=1)
    old=x[a[:,24]]-np.median(x[a[:,25:29]],axis=1)
    return x,dx,aa,old,ok
def run():
    path=Path('exotic54/private_predictions.npz')
    assert sha256(path.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(path) as a:t,y,q,p=[a[k] for k in ('t','y','cut','prior')]
    assert np.all(t<year(2022))
    x,dx,aa,old,ok=encode(t,q,p)
    for k in np.flatnonzero(ok)[:25]:
        a=q.copy();a[k+1]*=2
        q1=encode(t[k-28:k+2],a[k-28:k+2],p[k-28:k+2])
        for val,base in zip(q1,(x,dx,aa,old,ok)):
            assert val[28]==base[k]
    ev=t>=year(2018);ye=y[ev];ref=(q[ev]>=p[ev])==ye
    print('CUT',ba(ye,ref),'n',sum(ev),'common',sum(ev&ok))
    for k,sub in [('motion',dx),('absrank',abs(x)),('ancient',aa),('lag',old)]:
        out=q.copy()
        for yr in range(2018,2022):
            lo=year(yr);hi=year(yr+1);tr=(t<lo-20*D)&ok;te=(lo<=t)&(t<hi)&ok
            b0=sub
            if k=='absrank':
                v=np.sort(sub[tr]);b0=np.searchsorted(v,sub,side='right')/len(v)
            V=np.c_[x,b0]
            u=V[tr].mean(0);sd=np.maximum(V[tr].std(0),1e-8)
            A=(V[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(2),A.T@(y[tr]-q[tr])/len(A))
            out[te]=np.clip(q[te]+.25*((V[te]-u)/sd)@b,0,1)
        z=out[ev];hit=(z>=p[ev])==ye;d=hit.astype(int)-ref
        print(k,ba(ye,hit),float(np.mean((z-ye)**2)),int(sum(d==1)),int(sum(d==-1)),ci(ye,d,t[ev]))
if __name__=='__main__':run()
