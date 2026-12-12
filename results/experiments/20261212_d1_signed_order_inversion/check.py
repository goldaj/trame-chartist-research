from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci,get
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
def features(t,p,i):
    ix=i[:,None]-np.arange(8,-1,-1)
    assert (ix>=0).all()
    ok=(t[ix]==t[i,None]-np.arange(8,-1,-1)*DAY).all(1)
    x=np.diff(np.log(p[ix,-1]))
    a=get(x);r=get(np.roll(x,4,axis=1))
    return np.array([a[:,[0,1,3]],a[:,[0,2,3]],np.c_[a[:,0],r[:,1],a[:,3]]]),ok
def run():
    x=np.array([[-1,-3,1,3,0,0,0,0],[-3,1,-1,3,0,0,0,0]],float)
    assert np.array_equal(np.sort(x[0]),np.sort(x[1])) and get(x)[0,1]!=get(x)[1,1]
    end,a=read('H1',Path('input'),H);z=end<END;end,a=end[z],a[z]
    assert sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1];base=encode(t,p,i,v)['additive']
    f,ok=features(t,p,i)
    assert np.all(target<END) and base.shape[1]==14
    for j in np.flatnonzero(ok)[:25]:
        copy=p.copy();copy[i[j]+1,-1]*=12
        z,_=features(t,copy,i[j:j+1])
        np.testing.assert_array_equal(z[:,0],f[:,j])
    q=np.zeros(len(i));pr=np.zeros(len(i));res=np.zeros((3,len(i)))
    ev=np.zeros(len(i),bool)
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e);ev|=te
        ref=fit(base[tr],y[tr]);q[te]=predict(base[te],ref);pr[te]=ref['prior']
        main=te&ok;train=tr&ok
        res[:,te]=q[te]
        for j in range(len(f)):
            xx=np.c_[base,10*f[j]]
            m=fit(xx[train],y[train]);assert m['prior']==ref['prior']
            res[j,main]=predict(xx[main],m)
    assert ev.sum()==1826
    ye=y[ev];rh=(q[ev]>pr[ev])==ye;assert round(ba(ye,rh),6)==54.520562
    print('sample',ev.sum(),(ok&ev).sum(),'rotation differences',int(((f[0,:,1]!=f[2,:,1])&ev&ok).sum()))
    for name,p in [('TWIN',q),*zip(['order','mass','rotation'],res)]:
        hit=(p[ev]>pr[ev])==ye;d=hit.astype(int)-rh
        print(name,ba(ye,hit),float(np.mean((p[ev]-ye)**2)),int((d==1).sum()),int((d==-1).sum()),ci(ye,d,target[ev]))
if __name__=='__main__':run()
