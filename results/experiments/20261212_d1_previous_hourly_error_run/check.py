import numpy as np
from pathlib import Path
from hashlib import sha256
from order_helper import ba,ci,END,H
PINS={'daily39':'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',
      'exotic54':'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'}
def load(k):
    f=Path(k)/'private_predictions.npz';assert sha256(f.read_bytes()).hexdigest()==PINS[k]
    with np.load(f) as a:return dict(a)
def go():
    d=load('daily39');h=load('exotic54')
    t,y,q,p=(d[k] for k in ('t','y','additive','prior'));y=y.astype(bool);origin=t-86400
    assert (t<END).all() and (origin%86400==0).all() and (h['t']<END).all()
    train=t<np.datetime64('2020','s').astype(int);m=~train
    mark=(h['t']<np.datetime64('2020','s').astype(int));assert mark.any()
    err=h['y'].astype(float)-(h['cut']>h['prior'])
    raw=h['y'].astype(float)-h['y'][mark].mean()
    full=q>p; agrees=full==(d['hours3']>p)
    def take(v,days=0):
        wanted=origin[:,None]-days*86400-H*np.arange(24,0,-1)
        assert np.all(wanted<origin[:,None])
        j=np.clip(np.searchsorted(h['t'],wanted),0,len(h['t'])-1)
        return v[j],(h['t'][j]==wanted).all(1)
    def fields(z):
        a,b=z[:,:18],z[:,18:]
        return np.c_[a.mean(1),abs(a).mean(1),b.mean(1),abs(b).mean(1)]
    f,k=take(err);r,j=take(err,1);pr,l=take(raw);ok=k&j&l
    print('supports',sum(train&ok),sum(m&ok),'agree',sum(train&ok&agrees),sum(m&ok&agrees),'base',ba(y[m],(full==y)[m]))
    for name,z,gate in [('fresh',f,agrees),('rotated',np.roll(f,6,axis=1),agrees),('delay',r,agrees),('price_only',pr,agrees),('unrestricted',f,np.ones(len(t),bool))]:
        a=fields(z);u=train&ok&gate
        x=(a-a[u].mean(0))/np.maximum(1e-12,a[u].std(0))
        v=x[u]
        beta=np.linalg.solve(v.T@v/u.sum()+.1*np.eye(x.shape[1]),v.T@(y[u]-q[u])/u.sum())
        pred=(q+np.where(ok&gate,x@beta,0))>p;hit=(pred==y)
        dif=hit.astype(int)-(full==y)
        print(name,ba(y[m],hit[m]),sum(dif[m]==1),sum(dif[m]==-1),ci(y[m],dif[m],t[m]))
if __name__=='__main__':go()
