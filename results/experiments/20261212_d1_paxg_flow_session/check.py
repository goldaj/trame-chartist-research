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
from twin_input import DAY,H,END,read,daily,cohort,encode,fit,predict
def go():
    ht,h=read('H1',Path('input'),H);n=np.searchsorted(ht,END);ht,h=ht[:n],h[:n]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    td,p=daily(ht-H,h[:,3]);tv,v=daily(ht-H,h[:,4]);np.testing.assert_equal(td,tv)
    i=cohort(td);t=td[i+1];o=td[i];assert np.all(t-o==DAY)
    y=p[i+1,-1]>p[i,-1]; x=encode(td,p,i,v)['additive']
    q=np.full(len(y),np.nan);pr=np.full(len(y),np.nan)
    for yr in range(2017,2022):
        te=(t>=int(np.datetime64(str(yr),'s').astype(int)))&(t<int(np.datetime64(str(yr+1),'s').astype(int)))
        tr=t<int(np.datetime64(str(yr),'s').astype(int))-20*DAY
        mdl=fit(x[tr],y[tr]);q[te]=predict(x[te],mdl);pr[te]=mdl['prior']
    full=np.isfinite(q); assert full.sum()==1826 and round(ba(y[full],(q[full]>pr[full])==y[full]),3)==54.521
    a=sources();times=a[:,0].astype(int)
    def frame(c):
        goals=c[:,None]-np.arange(24,-1,-1)*H
        j=np.clip(np.searchsorted(times,goals),0,len(a)-1)
        same=np.all(times[j]==goals,1)
        b=np.take(a,j,axis=0)
        v=np.c_[b[:,1:13,2].sum(1),b[:,13:,2].sum(1)]
        buys=np.c_[b[:,1:13,4].sum(1),b[:,13:,4].sum(1)]
        trades=np.c_[b[:,1:13,3].sum(1),b[:,13:,3].sum(1)]
        ok=same & (v[:,0]>0)&(v[:,1]>0)
        r=np.divide(buys,v,out=np.zeros_like(v),where=v>0)
        total=np.divide(buys.sum(1),v.sum(1),out=np.zeros(len(v)),where=v.sum(1)>0)
        f=np.c_[2*total-1,2*(r[:,1]-r[:,0])]
        act=np.c_[np.log1p(trades.sum(1)),np.log1p(trades[:,1])-np.log1p(trades[:,0])]
        price=np.log(b[:,:,1]);px=np.c_[price[:,24]-price[:,0],price[:,24]-2*price[:,12]+price[:,0]]
        return (f,act,px),ok
    (f,activity,price),ok=frame(o-H)
    (lag,_,_),qok=frame(o-H-7*DAY)
    ok &= qok
    tr=(t<Y2021-20*DAY)&ok&full; m=(t>=Y2021)&full; te=ok&m
    assert m.sum()==365 and t[m].max()<Y2022
    print('training',tr.sum(),'monitor',m.sum(),'covered',te.sum(),
          'imbalance signs',int((f[te,0]>0).sum()),int((f[te,0]<0).sum()))
    ref=(q[m]>pr[m])==y[m];print('twin',ba(y[m],ref),float(np.mean((q[m]-y[m])**2)))
    for label,x in [('flow',f),('activity',activity),('price',price),('lag',lag)]:
        u=x[tr].mean(0);sd=np.maximum(1e-8,x[tr].std(0));aa=(x[tr]-u)/sd
        beta=np.linalg.solve(aa.T@aa/len(aa)+.1*np.eye(2),aa.T@(y[tr]-q[tr])/len(aa))
        out=q.copy();out[te]=np.clip(q[te]+.25*((x[te]-u)/sd)@beta,0,1)
        hit=(out[m]>pr[m])==y[m];d=hit.astype(int)-ref
        print(label,ba(y[m],hit),np.mean((out[m]-y[m])**2),int((d==1).sum()),int((d==-1).sum()),ci(y[m],d,t[m]))
if __name__=='__main__':go()
