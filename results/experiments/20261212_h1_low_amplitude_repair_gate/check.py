from pathlib import Path
from hashlib import sha256
import numpy as np
from m1_input import get,stamp,H,D
from order_helper import ba,ci
from research.token_grammar.wickchoir import read
from research.s3r_exotic.contribution import groups
def fields(a,t,lag):
    stop=t-H-60-lag; end=(stop-stamp(2017))//60-1
    idx=end[:,None]-np.arange(60,-1,-1)
    assert np.all(stamp(2017)+(idx+1)*60<t[:,None]-H)
    v=a[np.clip(idx,0,len(a)-1),3]
    has=(idx>=0).all(1)&np.isfinite(v).all(1)&(v>0).all(1)
    v=np.log(np.where(has[:,None],v,1))
    u=abs(np.diff(v))
    out=np.c_[abs(v[:,-1]-v[:,0]),np.median(u,axis=1),
              (np.median(u[:,-5:],axis=1)+1e-8)/(np.median(u[:,:5],axis=1)+1e-8),
              abs(v[:,-1]-np.median(v[:,-5:],axis=1))]
    return out,has
def run():
    t,y,q,p,a=get();k=t>=stamp(2017);t,y,q,p=t[k],y[k].astype(bool),q[k],p[k]
    path=Path('exotic115/private_predictions.npz')
    assert sha256(path.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
    with np.load(path) as n:
        for name,value in [('t',t),('y',y),('cut',q),('prior',p)]:np.testing.assert_array_equal(n[name][k],value)
        g=n['min5'][k]
    ht,b=read('H1',Path('input'),H);m=ht<stamp(2022);ht,b=ht[m],b[m]
    assert sha256(ht.astype('<i8').tobytes()+b.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    amp,labels=groups(t,ht-H,b[:,3]);np.testing.assert_array_equal(y,labels)
    small=amp==0;full=q>p; cens=g>p
    x,use=fields(a,t,0);xp,have=fields(a,t,7*D)
    ev=t>=stamp(2020);train=(~ev)&use;shared=use&have
    def scale(u):
        return np.c_[np.ones(len(u)),(u-x[train].mean(0))/np.maximum(1e-12,x[train].std(0))]
    f=scale(x);v=f[train];n=len(v)
    coef=np.linalg.solve(v.T@v/n+np.diag([0,.1,.1,.1,.1]),v.T@small[train]/n)
    pred, lag=f@coef,scale(xp)@coef
    a,b=np.quantile(pred[train],.75),np.quantile(x[train,3],.25)
    q1=shared&(pred>=a);q2=q1&(x[:,3]<=b);q3=shared&(lag>=a)&(xp[:,3]<=b)
    print('train/mon',train.sum(),ev.sum(),'fraction small',np.mean(small[ev]), 'cutoffs',a,b)
    for name,m in [('cut',np.zeros(len(t),bool)),('censor',np.ones(len(t),bool)),('high amp risk score only',q1),('primary low mark gap',q2),('both lag 7d',q3)]:
        hit=np.where(m,cens,full)==y; delta=hit.astype(int)-(full==y)
        print(name,int(sum(m&ev)),float(np.mean(small[m&ev])) if (m&ev).any() else 0,
              ba(y[ev],hit[ev]),int(sum(delta[ev]==1)),int(sum(delta[ev]==-1)),ci(y[ev],delta[ev],t[ev]))
if __name__=='__main__':run()
