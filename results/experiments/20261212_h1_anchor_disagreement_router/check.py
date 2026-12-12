from pathlib import Path
from hashlib import sha256
import numpy as np
from m1_input import get,stamp,H,D
from order_helper import ba,ci

def feat(a,t,lag):
    end=t-H-lag
    k=(end-stamp(2017))//60-1
    pos=k[:,None]-np.arange(5,-1,-1)
    assert np.all(stamp(2017)+(pos+1)*60<=t[:,None]-H)
    v=a[np.clip(pos,0,len(a)-1),3]
    mask=((pos>=0)&(pos<len(a))).all(1)&np.isfinite(v).all(1)&(v>0).all(1)
    v=np.log(np.where(v>0,v,np.nan))
    dv=np.diff(v,axis=1)
    f=np.c_[abs(v[:,-1]-np.median(v[:,-5:],axis=1)),(v[:,-1]-v[:,0])/np.maximum(1e-12,abs(dv).sum(1))]
    return np.where(mask[:,None],f,np.nan)

def pick(x,fit,use,z,w,p,c):
    avg=x[fit].mean(0); sd=np.maximum(1e-12,x[fit].std(0))
    u=np.c_[np.ones(len(x)),(x-avg)/sd]
    v=u[fit]*np.sqrt(w[fit])[:,None]
    pen=np.diag([0]+[.1]*x.shape[1])
    coef=np.linalg.solve(v.T@v/fit.sum()+pen,v.T@(z[fit]*np.sqrt(w[fit]))/fit.sum())
    route=use&(u@coef>.5)
    return np.where(route,c,p),coef,int(fit.sum())

def run():
    t,y,q,p,a=get();k=t>=stamp(2017);t,y,q,p=t[k],y[k].astype(bool),q[k],p[k]
    path=Path('exotic115/private_predictions.npz')
    assert sha256(path.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
    with np.load(path) as n:
        for name,value in [('t',t),('y',y),('cut',q),('prior',p)]:np.testing.assert_array_equal(n[name][k],value)
        g=n['min5'][k]
    full=q>p; cens=g>p; diff=full!=cens
    train=t<stamp(2020); monitor=~train; w=np.where(y,.5/y[train].mean(),.5/(~y[train]).mean())
    margins=np.abs(np.c_[q-p,g-p])
    fresh=feat(a,t,0); stale=feat(a,t,7*D)
    # Restrict the learned routes to common feature support; full cohort remains scored.
    eligible=diff&np.isfinite(np.c_[fresh,stale]).all(1)
    cases=[('cut',full),('censor',cens)]
    print('train/mon',train.sum(),monitor.sum(),'disagree',sum(diff&train),sum(diff&monitor),'effective full/lag support',sum(eligible&train),sum(eligible&monitor))
    for label,x in [('only margin',margins),('fresh',np.c_[margins,fresh]),('delayed',np.c_[margins,stale])]:
        z,c,n=pick(x,eligible&train,eligible&monitor,cens==y,w,full,cens)
        print(label,'coeff',c,'fit',n);cases.append((label,z))
    for label,z in cases:
        for name,m in [('all',monitor),('2020',monitor&(t<stamp(2021))),('2021',t>=stamp(2021))]:
            ym=y[m];hits=z[m]==ym;d=hits.astype(int)-(full[m]==ym)
            print(label,name,len(ym),round(ba(ym,hits),6),round(ba(ym,d),6),[int((d==g).sum()) for g in (1,-1)],ci(ym,d,t[m]))
if __name__=='__main__':run()
