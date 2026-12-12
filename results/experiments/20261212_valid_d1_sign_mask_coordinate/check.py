from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
def run():
    end,a=read('H1',Path('input'),H);z=end<END;end,a=end[z],a[z]
    assert sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1];base=encode(t,p,i,v)['additive']
    assert np.all(target<END) and base.shape[1]==14
    q=np.zeros(len(i));pr=np.zeros(len(i));res=np.zeros((2,len(i)))
    ev=np.zeros(len(i),bool)
    R=np.kron(np.eye(7),np.array([[.6,-.8],[.8,.6]]))
    np.testing.assert_allclose(R.T@R,np.eye(14),atol=1e-14)
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e);ev|=te
        ref=fit(base[tr],y[tr]);q[te]=predict(base[te],ref);pr[te]=ref['prior']
        where=np.flatnonzero(tr)
        halves=np.arange(len(where))<len(where)//2
        v=[fit(base[j],y[j]) for j in (where[halves],where[~halves])]
        w0=ref['weights'][1:]
        w=[m['weights'][1:]*ref['norm']/m['norm'] for m in v]
        raw=(base[te]-ref['mean'])/ref['norm']
        p0=np.clip(ref['weights'][0]+(raw@R.T)@(R@w0),0,1)
        np.testing.assert_allclose(q[te],p0,atol=1e-12,rtol=0)
        np.testing.assert_equal(q[te]>pr[te],p0>pr[te])
        for k,r in enumerate([np.eye(14),R]):
            w1=r@w0
            keep=np.all([np.sign(r@z)==np.sign(w1) for z in w],axis=0)
            res[k,te]=np.clip(ref['weights'][0]+(raw@r.T)@(w1*keep),0,1)
            print(yr,k,sum(keep))
        print('different decisions',yr,int(np.sum((res[0,te]>pr[te])!=(res[1,te]>pr[te]))))
    assert ev.sum()==1826
    ye=y[ev];rh=(q[ev]>pr[ev])==ye;assert round(ba(ye,rh),6)==54.520562
    for name,p in [('TWIN',q),*zip(['plain','rotated'],res)]:
        hit=(p[ev]>pr[ev])==ye;d=hit.astype(int)-rh
        print(name,ba(ye,hit),float(np.mean((p[ev]-ye)**2)),int((d==1).sum()),int((d==-1).sum()),ci(ye,d,target[ev]))
if __name__=='__main__':run()
