from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci,END
from twin_input import read,daily,cohort,H
def run():
    ht,h=read('H1',Path('input'),H);z=ht<END;ht,h=ht[z],h[z]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(ht-H,h[:,3]);i=cohort(t);i=i[t[i+1]>=np.datetime64('2017','s').astype(int)]
    d=t[i+1];y=p[i+1,-1]>p[i,-1]
    path=Path('daily39/private_predictions.npz')
    assert sha256(path.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    assert len(d)==1826 and (d<END).all() and (t[i]+86400==d).all()
    with np.load(path) as a:
        np.testing.assert_array_equal(a['t'],d);np.testing.assert_array_equal(a['y'],y)
        full=a['additive']>a['prior'];short=a['hours3']>a['prior']
    early=np.sign(p[:,20]-p[:,0]);late=np.sign(p[:,23]-p[:,20]);head=np.sign(p[:,3]-p[:,0])
    now=early*late;front=early*head
    k=np.searchsorted(t,t[i]-7*86400);lag=np.where(t[k]==t[i]-7*86400,now[k],np.nan)
    train=d<np.datetime64('2020','s').astype(int); monitor=~train
    w=np.where(y,.5/y[train].mean(),.5/(~y[train]).mean())
    delta=(short==y).astype(int)-(full==y);different=full!=short
    assert np.isfinite(np.c_[now[i],front[i],lag]).all()
    def fit(groups):
        flip=np.zeros(len(d),bool);counts=[]
        for side in [False,True]:
            f=(full==side)&different
            tr=f&train
            u=np.dot(w[tr],delta[tr])/(w[tr].sum()+8)
            if groups is None:
                flip[f]=u>0
                continue
            for g in [-1,0,1]:
                m=f&(groups==g);q=m&train
                r=(np.dot(w[q],delta[q])+8*u)/(w[q].sum()+8)
                flip[m]=(q.sum()>=10) and r>0
                counts.append((str(int(side)),g,int(q.sum()),int(sum(m&monitor)),bool((q.sum()>=10) and r>0)))
        print('cells',counts)
        return np.where(flip,short,full)
    arms=dict(full=full,parent=fit(None),fresh=fit(now[i]),front=fit(front[i]),lag=fit(lag))
    for name,p in arms.items():
        m=monitor;ym=y[m];hit=p[m]==ym;diff=hit.astype(int)-(full[m]==ym)
        print(name,len(ym),round(ba(ym,hit),6),int((diff==1).sum()),int((diff==-1).sum()),ci(ym,diff,d[m]))
if __name__=='__main__':run()
