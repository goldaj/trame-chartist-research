import numpy as np
from m1_input import get,stamp,H
from order_helper import ba,ci
def encode(path,width,mode):
    n=len(path); s=np.zeros(n); last=np.zeros(n); age=np.full(n,30.); count=np.zeros(n)
    if mode=='fixed5':
        for j in range(5,31,5):
            token=np.sign(path[:,j]-path[:,j-5]); emit=token!=0
            s+=token;last=np.where(emit,token,last); count+=emit;age=np.where(emit,30-j,age)
    else:
        lo=path[:,0]-width; hi=path[:,0]+width
        for j in range(1,31):
            a=path[:,j]-width;b=path[:,j]+width
            token=(a>hi).astype(int)-(b<lo)
            emit=token!=0
            s+=token; last=np.where(emit,token,last);count+=emit;age=np.where(emit,30-j,age)
            if mode=='intersection':lo=np.where(emit,a,np.maximum(lo,a));hi=np.where(emit,b,np.minimum(hi,b))
            else:lo=np.where(emit,a,lo);hi=np.where(emit,b,hi)
    return np.c_[s,last,age,count]
def go():
    t,y,q,p,a=get();k=t>=stamp(2017);t,y,q,p=t[k],y[k].astype(bool),q[k],p[k]
    assert len(t)==43800 and np.all(t<stamp(2022))
    stop=t-H-60
    end=(stop-stamp(2017))//60-1
    idx=end[:,None]-np.arange(60,-1,-1)
    assert np.all(stamp(2017)+(idx+1)*60<t[:,None]-H)
    v=a[np.clip(idx,0,len(a)-1),3]
    has=(idx>=0).all(1)&np.isfinite(v).all(1)&(v>0).all(1)
    v=np.log(np.where(has[:,None],v,1))
    w=np.maximum(1e-8,np.median(abs(np.diff(v[:,:31])),axis=1));z=v[:,30:]
    tr=(t<stamp(2020))&has; mon=t>=stamp(2020)
    full=q>p
    print('has/train/mon',sum(has),sum(tr),sum(mon&has),'cut',ba(y[mon],(full==y)[mon]))
    np.testing.assert_array_equal(encode(z,w,'intersection')[:,3],encode(z[:,::-1],w,'intersection')[:,3])
    for mode,f in [('intersection',encode(z,w,'intersection')),('fixed_anchor',encode(z,w,'fixed_anchor')),
                   ('fixed5',encode(z,w,'fixed5')),('reverse',encode(z[:,::-1],w,'intersection'))]:
        x=(f-f[tr].mean(0))/np.maximum(1e-12,f[tr].std(0))
        v=x[tr]
        b=np.linalg.solve(v.T@v/tr.sum()+.1*np.eye(x.shape[1]),v.T@(y[tr]-q[tr])/tr.sum())
        pred=(q+np.where(has,x@b,0))>p
        d=(pred==y).astype(int)-(full==y)
        print(mode,np.mean(f[mon&has,3]),np.mean(f[mon&has,3]>0),ba(y[mon],(pred==y)[mon]),
              int(sum(d[mon]==1)),int(sum(d[mon]==-1)),ci(y[mon],d[mon],t[mon]))
if __name__=='__main__':go()
