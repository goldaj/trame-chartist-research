from pathlib import Path
from hashlib import sha256
import numpy as np
from twin_input import DAY,H,END,read,daily,cohort,encode,fit,predict

PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
def stamp(y):return int(np.datetime64(str(y),'s').astype(int))
def ba(y,hit):return 50*(hit[y].mean()+hit[~y].mean())
def normweights(y,w):
    out=w.astype(float).copy()
    for cl in (False,True):out[y==cl]/=out[y==cl].mean()
    return out
def ridge(h,y,w,g):
    lam=np.diag([0]+[.1]*(h.shape[1]-1))
    return np.clip(g@np.linalg.solve(h.T@(h*w[:,None])/len(y)+lam,
                                    h.T@(y*w)/len(y)),0,1)
def ci(y,d,mon):
    cells=[]
    for mo in np.unique(mon):
        j=mon==mo
        cells.append([j[y].sum(),j[~y].sum(),d[j&y].sum(),d[j&~y].sum()])
    cells=np.array(cells);rng=np.random.default_rng(20261212)
    z=cells[rng.integers(len(cells),size=(2000,len(cells)))].sum(1)
    return list(np.quantile(50*(z[:,2]/z[:,0]+z[:,3]/z[:,1]),[.025,.975]))
def pava(row):
    st=[]
    for v in row:
        st.append([float(v),1])
        while len(st)>1 and st[-2][0]/st[-2][1]<st[-1][0]/st[-1][1]:
            b=st.pop();a=st.pop();st.append([a[0]+b[0],a[1]+b[1]])
    return np.repeat([a/b for a,b in st],[b for a,b in st])
def main():
    np.testing.assert_allclose(pava((.8,.4,.6,.3,.2)),(.8,.5,.5,.3,.2),atol=1e-14)
    ht,h=read('H1',Path('input'),H);n=np.searchsorted(ht,END);ht,h=ht[:n],h[:n]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()==PIN
    t,p=daily(ht-H,h[:,3]);tv,v=daily(ht-H,h[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];assert np.all(target-t[i]==DAY)
    ret=np.log(p[i+1,-1]/p[i,-1])
    y=p[i+1,-1]>p[i,-1]; x=encode(t,p,i,v)['additive']
    lab=ret[:,None]>np.array([-.03,-.01,0,.01,.03])
    lab[:,2]=y; assert (np.diff(lab.astype(int),axis=1)<=0).all()
    q=np.full(lab.shape,np.nan); prior=np.full(len(y),np.nan)
    for yr in range(2017,2022):
        te=(target>=stamp(yr))&(target<stamp(yr+1))
        tr=target<stamp(yr)-20*DAY
        mdl=fit(x[tr],y[tr]);prior[te]=mdl['prior']
        for k in range(5):q[te,k]=predict(x[te],fit(x[tr],lab[tr,k]))
        np.testing.assert_allclose(q[te,2],predict(x[te],mdl),atol=1e-14,rtol=0)
    m=np.isfinite(prior); assert m.sum()==1826 and target[m].max()<stamp(2022)
    q,prior,lab,y,t=q[m],prior[m],lab[m],y[m],target[m]
    ref=(q[:,2]>prior)==y; assert round(ba(y,ref),3)==54.521
    full=np.array([pava(row) for row in q])
    lock=np.array([np.r_[np.maximum(pava(row[:2]),row[2]),row[2],np.minimum(pava(row[3:]),row[2])] for row in q])
    assert np.all(np.diff(full,axis=1)<=1e-15) and np.all(np.diff(lock,axis=1)<=1e-15)
    order_v=(np.diff(q,axis=1)>1e-14)
    print('violation_rows',int(order_v.any(1).sum()),'edges',order_v.sum(0),
          'central_changed',int((abs(full[:,2]-q[:,2])>1e-14).sum()))
    mon=t.astype('datetime64[s]').astype('datetime64[M]')
    for key,p in [('raw',q),('PAVA',full),('locked',lock)]:
        hit=(p[:,2]>prior)==y; d=hit.astype(int)-ref
        print(key,float(ba(y,hit)),float(np.mean((p[:,2]-y)**2)),float(np.mean((p-lab)**2)),int((d==1).sum()),int((d==-1).sum()),ci(y,d,mon))
if __name__=='__main__':main()
