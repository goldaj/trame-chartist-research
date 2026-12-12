from pathlib import Path
import numpy as np
from hashlib import sha256
from zipfile import ZipFile
from csv import reader
from io import TextIOWrapper
Y2021=int(np.datetime64('2021','s').astype(int))
Y2022=int(np.datetime64('2022','s').astype(int))
H=3600
def sources():
    rows=[]; rejected=0; paths=sorted(Path('gold803/source').glob('PAXGUSDT-1h-*.zip'))
    assert len(paths)==16
    for p in paths:
        h=sha256(p.read_bytes()).hexdigest()
        assert h==Path(str(p)+'.CHECKSUM').read_text().split()[0]
        with ZipFile(p) as z, z.open(z.namelist()[0]) as f:
            for a in reader(TextIOWrapper(f)):
                if int(a[0])%3600000 or int(a[6])!=int(a[0])+3599999:
                    rejected+=1; continue
                rows.append(((int(a[6])+1)//1000,float(a[4]),float(a[5]),int(a[8]),float(a[9])))
    print('rejected timestamp rows',rejected)
    assert rejected==5
    out=np.array(rows)
    assert np.all(np.diff(out[:,0])>0) and out[-1,0]<=Y2022
    assert (out[:,1]>0).all() and (out[:,2:]>=0).all() and np.all(out[:,4]<=out[:,2]+1e-10)
    return out
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def ci(y,d,t):
    m=t.astype('datetime64[s]').astype('datetime64[M]')
    a=np.array([[((m==j)&y).sum(),((m==j)&~y).sum(),d[(m==j)&y].sum(),d[(m==j)&~y].sum()]
                for j in np.unique(m)])
    v=a[np.random.default_rng(20261212).integers(len(a),size=(2000,len(a)))].sum(1)
    return list(np.quantile(50*(v[:,2]/v[:,0]+v[:,3]/v[:,1]),[.025,.975]))
def go():
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t,y,q,prior=[n[k] for k in ('t','y','cut','prior')]
    assert np.all(t<Y2022)
    a=sources();times=a[:,0].astype(int)
    valid=np.ones(len(a),bool);valid[:24]=False
    expected=times[:,None]-np.arange(24,-1,-1)*H
    idx=np.searchsorted(times,expected)
    idx=np.clip(idx,0,len(a)-1)
    assert np.all(times<Y2022+1)
    valid &= np.all(times[idx]==expected,1)&(a[:,2]>0)
    ratio=np.divide(a[:,4],a[:,2],out=np.zeros(len(a)),where=a[:,2]>0)
    imbalance=2*ratio-1
    surprise=np.log((1+a[:,3])/(1+np.median(a[idx[:,:24],3],axis=1)))
    flows=np.c_[imbalance,imbalance*surprise]
    tx=np.c_[surprise,np.log1p(a[:,3])]
    px=np.log(a[:,1]);p0=np.c_[px-px[idx[:,-2]],px-px[idx[:,0]]]
    j=t-2*H;lag=j-24*H
    k=np.clip(np.searchsorted(times,j),0,len(a)-1);b=np.clip(np.searchsorted(times,lag),0,len(a)-1)
    ok=(times[k]==j)&(times[b]==lag)&valid[k]&valid[b]
    assert np.all(times[k[ok]]<=t[ok]-2*H)
    tr=(t<Y2021-20*H)&ok; m=t>=Y2021; te=m&ok
    print('training',tr.sum(),'monitor',m.sum(),'covered',te.sum(),'pos_neg_balanced',
          int((imbalance[k[te]]>0).sum()),int((imbalance[k[te]]<0).sum()),int((imbalance[k[te]]==0).sum()))
    assert m.sum()==8760
    z=(q[m]>=prior[m])==y[m];print('CUT',ba(y[m],z))
    for label,x in [('flow',flows[k]),('activity',tx[k]),('price',p0[k]),('lag',flows[b])]:
        u=x[tr].mean(0);sd=np.maximum(1e-8,x[tr].std(0));aa=(x[tr]-u)/sd
        beta=np.linalg.solve(aa.T@aa/len(aa)+.1*np.eye(2),aa.T@(y[tr]-q[tr])/len(aa))
        out=q.copy();out[te]=np.clip(q[te]+.25*((x[te]-u)/sd)@beta,0,1)
        h=(out[m]>=prior[m])==y[m];d=h.astype(int)-z
        print(label,ba(y[m],h),float(np.mean((out[m]-y[m])**2)),int((d==1).sum()),int((d==-1).sum()),ci(y[m],d,t[m]))
if __name__=='__main__':go()
