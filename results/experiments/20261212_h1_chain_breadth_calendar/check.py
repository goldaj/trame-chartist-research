from pathlib import Path
from hashlib import sha256
import sys,json
import numpy as np
DAY=86400
def stamp(s):return int(np.datetime64(s,'s').astype(int))
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()]
                for j in np.unique(m)])
    s=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(s[:,2]/s[:,0]+s[:,3]/s[:,1]),[.025,.975]))

def go(path):
    b=path.read_bytes()
    assert sha256(b).hexdigest()=='29cdf1ab53b44df33a522080e4af06a0f616ca3690406a28cccf9f7b8f0ee378'
    z=json.loads(b)['data']; dt=np.array([stamp(v['time'][:10]) for v in z])
    assert len(dt)==365 and dt[0]==stamp('2021') and dt[-1]<stamp('2022') and np.all(np.diff(dt)==DAY)
    raw=np.array([[float(v['AdrActCnt']),float(v['TxCnt'])] for v in z])
    assert (raw>0).all()
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t,y,q,pr=[n[key] for key in ('t','y','cut','prior')]
    o=t-3600
    assert np.all(t<stamp('2022'))
    k=np.searchsorted(dt+3*DAY,o,side='right')-1
    ok=k>=14;k0=np.maximum(k,14)
    tr=(t>=stamp('2021'))&(t<stamp('2021-06-11'))&ok
    m=(t>=stamp('2021-07-01'))&(t<stamp('2022'));te=m&ok
    print('covered',tr.sum(),te.sum(),m.sum())
    assert np.all(dt[k[te]]+3*DAY<=o[te])
    l=np.log(raw)
    l=np.c_[l,l[:,0]-l[:,1]]
    def delta(j,lag=0):
        i=k0-lag
        return np.c_[l[i,j]-l[i-1,j],l[i,j]-l[i-7,j]]
    dow=(dt[k0]//DAY+3)%7
    cal=np.c_[dow>=5,dow==0]
    ps={'cut':q}
    w=1/np.bincount(k[tr],minlength=len(dt))[k[tr]];w/=w.sum()
    print('train and monitor unique source dates',len(set(k[tr])),len(set(k[te])))
    for key,x in [('addresses',delta(0)),('tx',delta(1)),('ratio',delta(2)),('lag',delta(2,7)),('calendar',cal)]:
        u=w@x[tr];sd=np.maximum(1e-8,np.sqrt(w@((x[tr]-u)**2)))
        a=(x[tr]-u)/sd; r=y[tr]-q[tr]
        beta=np.linalg.solve(a.T@(a*w[:,None])+.1*np.eye(2),a.T@(r*w))
        out=q.copy();out[te]=np.clip(q[te]+.25*((x[te]-u)/sd)@beta,0,1)
        ps[key]=out
    h0=(q[m]>=pr[m])==y[m]
    assert m.sum()==4416 and round(ba(y[m],h0),3)==54.950
    for key,p in ps.items():
        h=(p[m]>=pr[m])==y[m]; d=h.astype(int)-h0
        print(key,ba(y[m],h),np.mean((p[m]-y[m])**2),int((d==1).sum()),int((d==-1).sum()),ci(y[m],d,t[m]))
if __name__=='__main__':go(Path(sys.argv[1]))
