from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci,END
def run():
    path=Path('daily39/private_predictions.npz')
    assert sha256(path.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(path) as a:
        d,y=a['t'],a['y'].astype(bool);full=a['additive']>a['prior'];short=a['hours3']>a['prior']
    assert len(d)==1826 and (d<END).all() and (d%86400==0).all()
    train=d<np.datetime64('2020','s').astype(int); monitor=~train
    w=np.where(y,.5/y[train].mean(),.5/(~y[train]).mean())
    delta=(short==y).astype(int)-(full==y);different=full!=short
    origin=d-86400
    week=lambda delay: ((origin//86400+3-delay)%7)>=5
    def fit(groups):
        flip=np.zeros(len(d),bool)
        for side in [False,True]:
            f=(full==side)&different
            tr=f&train
            u=np.dot(w[tr],delta[tr])/(w[tr].sum()+8)
            print('parent',side,tr.sum(),u)
            if groups is None:
                flip[f]=u>0
                continue
            for g in [False,True]:
                m=f&(groups==g);q=m&train
                r=(np.dot(w[q],delta[q])+8*u)/(w[q].sum()+8)
                print('child',side,g,q.sum(),r);flip[m]=r>0
        return np.where(flip,short,full)
    arms=dict(full=full,censor=short,maximum=full|short,minimum=full&short,
              direction=fit(None),weekend=fit(week(0)),stale=fit(week(1)))
    for name,p in arms.items():
        for label,m in [('2020-21',monitor),('2020',monitor&(d<np.datetime64('2021','s').astype(int))),('2021',d>=np.datetime64('2021','s').astype(int))]:
            ym=y[m]; hit=p[m]==ym; dd=hit.astype(int)-(full[m]==ym)
            print(name,label,round(ba(ym,hit),6),[round(100*hit[ym==k].mean(),6) for k in (0,1)],int((dd==1).sum()),int((dd==-1).sum()),ci(ym,dd,d[m]))
if __name__=='__main__':run()
