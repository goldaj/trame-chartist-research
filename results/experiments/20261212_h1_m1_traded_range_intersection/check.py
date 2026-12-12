import numpy as np
from m1_input import get,stamp,H
from order_helper import ba,ci
def encode(lo,hi,contract):
    a=lo[:,0].copy();b=hi[:,0].copy()
    n=len(a);s=np.zeros(n);last=np.zeros(n);age=np.full(n,30.);count=np.zeros(n)
    for j in range(1,31):
        u=lo[:,j];v=hi[:,j]
        token=(u>b).astype(int)-(v<a); hit=token!=0
        s+=token;last=np.where(hit,token,last); count+=hit;age=np.where(hit,30-j,age)
        a=np.where(hit,u,np.maximum(a,u) if contract else a)
        b=np.where(hit,v,np.minimum(b,v) if contract else b)
        assert np.all(a<=b)
    return np.c_[s,last,age,count]
def go():
    t,y,q,p,a=get();k=t>=stamp(2017);t,y,q,p=t[k],y[k].astype(bool),q[k],p[k]
    assert len(t)==43800 and np.all(t<stamp(2022))
    stop=t-H-60;end=(stop-stamp(2017))//60-1;idx=end[:,None]-np.arange(30,-1,-1)
    assert np.all(stamp(2017)+(idx+1)*60<t[:,None]-H)
    v=a[np.clip(idx,0,len(a)-1)][:,:,[1,2,3]]
    has=(idx>=0).all(1)&np.isfinite(v).all((1,2))&(v>0).all((1,2))&((v[:,:,0]>=v[:,:,2])&(v[:,:,1]<=v[:,:,2])).all(1)
    high,low,c=np.moveaxis(np.log(np.where(has[:,None,None],v,1)),-1,0)
    ln=c-low;up=high-c
    tr=(t<stamp(2020))&has;mon=t>=stamp(2020);full=q>p
    print('has/train/mon',sum(has),sum(tr),sum(mon&has),'cut',ba(y[mon],(full==y)[mon]))
    for mode,f in [('intersection',encode(low,high,True)),('ancre',encode(low,high,False)),
                   ('reflected',encode(c-up,c+ln,True)),
                   ('shifted',encode(c-np.roll(ln,7,axis=1),c+np.roll(up,7,axis=1),True))]:
        x=(f-f[tr].mean(0))/np.maximum(1e-12,f[tr].std(0))
        v=x[tr]
        b=np.linalg.solve(v.T@v/tr.sum()+.1*np.eye(x.shape[1]),v.T@(y[tr]-q[tr])/tr.sum())
        pred=(q+np.where(has,x@b,0))>p
        d=(pred==y).astype(int)-(full==y)
        print(mode,np.mean(f[mon&has,3]),np.mean(f[mon&has,3]>0),ba(y[mon],(pred==y)[mon]),
              int(sum(d[mon]==1)),int(sum(d[mon]==-1)),ci(y[mon],d[mon],t[mon]))
if __name__=='__main__':go()
