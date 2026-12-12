import numpy as np
import impact_input as imp
from m1_input import get,stamp,D
from order_helper import ba,ci
def pairs(r,v):
    a=abs(r);side=r>0;other=r<0;k=(r!=0)
    d=a.sum(1);m=v.sum(1)
    x=a/np.maximum(d[:,None],1e-14)
    vol=v/np.maximum(m[:,None],1e-14)
    def split(z):return np.c_[(side*z).sum(1),(other*z).sum(1)]
    ref=split(x-vol)
    zero=np.where(k,0,vol).sum(1)
    valid=(d>0)&(m>0)
    np.testing.assert_allclose(ref[valid].sum(1),zero[valid],atol=2e-15,rtol=0)
    target=vol.copy()
    last=np.max(np.where(k,np.arange(12)[None,:],0),axis=1)
    for j in range(12):
        i=k[:,j]
        target[i,j]=vol[i,last[i]]
        last=np.where(i,j,last)
    np.testing.assert_allclose(np.where(k,0,target).sum(1),zero,atol=1e-14,rtol=0)
    cond=split(x-target);ordinary=split(x-np.roll(vol,5,axis=1))
    return [ref,zero[:,None],(ref[:,0]-ref[:,1])[:,None],
            np.c_[ref[:,0]-ref[:,1],zero],
            np.c_[cond[:,0]-cond[:,1],zero],ordinary],valid
def run():
    t,y,q,p,a=get();imp.pairs=pairs
    f,ok=imp.collect(a,t)
    ev=t>=stamp(2018);ye=y[ev];ref=(q[ev]>=p[ev])==ye
    tol=1e-12
    print('volume_plates_nonzero',sum((f[1][:,0]>tol)&ok&ev),
      'ordinary_changed_flat',sum((abs(f[0].sum(1)-f[-1].sum(1))>tol)&ok&ev),
      'conditional_changed_contrast',sum((abs(f[4][:,0]-f[3][:,0])>tol)&ok&ev))
    results={}
    for k,V in zip(('residual','flat','contrast','two','perm','ordinary'),f):
        out=q.copy()
        for yr in range(2018,2022):
            lo=stamp(yr);hi=stamp(yr+1);tr=(t<lo-20*D)&ok;te=(lo<=t)&(t<hi)&ok
            u=V[tr].mean(0);sd=np.maximum(V[tr].std(0),1e-8)
            A=(V[tr]-u)/sd
            b=np.linalg.solve(A.T@A/len(A)+.1*np.eye(V.shape[1]),A.T@(y[tr]-q[tr])/len(A))
            out[te]=np.clip(q[te]+.25*((V[te]-u)/sd)@b,0,1)
        z=out[ev];hit=(z>=p[ev])==ye;d=hit.astype(int)-ref
        print(k,ba(ye,hit),float(np.mean((z-ye)**2)),int(sum(d==1)),int(sum(d==-1)),ci(ye,d,t[ev]))
        results[k]=hit.astype(int)
    d=results['two']-results['perm']
    print('two vs conditionally permuted',sum(d!=0),sum(d==1),sum(d==-1),ci(ye,d,t[ev]))
if __name__=='__main__':run()
