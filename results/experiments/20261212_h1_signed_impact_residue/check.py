from clock_guard import audit
import numpy as np
from m1_input import get,stamp,H,D
from order_helper import ba,ci
def pairs(r,v):
    a=abs(r);side=r>0;other=r<0
    d=a.sum(1);m=v.sum(1)
    x=a/np.maximum(d[:,None],1e-14)
    vol=v/np.maximum(m[:,None],1e-14)
    def split(z):return np.c_[(side*z).sum(1),(other*z).sum(1)]
    return [split(x-vol),split(x),split(vol),split(x-np.roll(vol,5,axis=1))],(d>0)&(m>0)
def collect(a,t):
    e=t[:,None]-H-300-np.arange(11,-1,-1)*300
    audit(t,e,300)
    ix=(e-stamp(2017))[:,:,None]//60-np.arange(5,0,-1)
    z=a[np.maximum(ix,0)]
    ok=(ix>=0).all((1,2))&np.isfinite(z).all((1,2,3))
    assert np.all(z[ok][:,:,:,[0,3]]>0) and np.all(z[ok][:,:,:,4]>=0)
    z[~ok]=1
    r=np.log(z[:,:,-1,3]/z[:,:,0,0]);v=z[:,:,:,4].sum(2)
    f,val=pairs(r,v)
    return f,ok&val
def run():
    t,y,q,p,a=get();f,ok=collect(a,t)
    for k in np.flatnonzero(ok)[:25]:
        i=(t[k]-H-stamp(2017))//60-1;old=a[i].copy();a[i]*=99
        w,o=collect(a,t[k:k+1]);a[i]=old
        for j in range(len(f)):
            np.testing.assert_array_equal(w[j][0],f[j][k])
    x=np.arange(12)[None,:]-3;v=1+abs(x)
    aa,_=pairs(x,v);bb,_=pairs(x*7,v*14)
    np.testing.assert_allclose(aa,bb,atol=1e-13)
    ev=t>=stamp(2018);ye=y[ev];ref=(q[ev]>=p[ev])==ye
    print('CUT',ba(ye,ref),'n',sum(ev),'common',sum(ev&ok),'coupling changes',sum(((f[0]!=f[-1]).any(1))&ev&ok))
    for k,V in zip(('residual','moves','volume','roll'),f):
        out=q.copy()
        for yr in range(2018,2022):
            lo=stamp(yr);hi=stamp(yr+1);tr=(t<lo-20*D)&ok;te=(lo<=t)&(t<hi)&ok
            u=V[tr].mean(0);sd=np.maximum(V[tr].std(0),1e-8)
            A=(V[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(2),A.T@(y[tr]-q[tr])/len(A))
            out[te]=np.clip(q[te]+.25*((V[te]-u)/sd)@b,0,1)
        z=out[ev];hit=(z>=p[ev])==ye;d=hit.astype(int)-ref
        print(k,ba(ye,hit),float(np.mean((z-ye)**2)),int(sum(d==1)),int(sum(d==-1)),ci(ye,d,t[ev]))
if __name__=='__main__':run()
