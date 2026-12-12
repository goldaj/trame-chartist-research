from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
def features(t,p,i):
    ix=i[:,None]-np.arange(35,-1,-1)
    ok=(ix>=0).all(1)
    ix=np.maximum(ix,0)
    ok&=(t[ix]==t[i,None]-np.arange(35,-1,-1)*DAY).all(1)
    x=np.sign(np.diff(np.log(p[ix,-1])))
    a=x[:,34-np.array([6,13,20,27])]; recent=np.zeros_like(a);recent[:,0]=a[:,0]
    comp=np.zeros_like(a);comp[:,0]=a.mean(1);comp[:,1]=(a[:,:2].sum(1)-a[:,2:].sum(1))/2
    arms=[a]
    for seed in range(32):
        perm=a.copy()
        for pair in range(2):
            z=(t[i]//DAY+1).astype(np.uint64)+np.uint64(pair+1)*np.uint64(0x891461187)+np.uint64(seed)*np.uint64(0x1838ac867)
            z=(z^(z>>30))*np.uint64(0xBF58476D1CE4E5B9)
            z=(z^(z>>27))*np.uint64(0x94D049BB133111EB)
            b=((z^(z>>31))&1).astype(bool)
            j=2*pair
            perm[b,j:j+2]=a[b,j:j+2][:,::-1]
        assert np.array_equal(a.reshape(-1,2,2).sum(2),perm.reshape(-1,2,2).sum(2))
        arms.append(perm)
    return np.array(arms),ok
def run():
    end,a=read('H1',Path('input'),H);z=end<END;end,a=end[z],a[z]
    assert sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1];base=encode(t,p,i,v)['additive']
    f,ok=features(t,p,i)
    assert np.all(target<END) and base.shape[1]==14
    for j in np.flatnonzero(ok & (target>=int(np.datetime64('2017','s').astype(int))))[:25]:
        copy=p.copy();copy[i[j]+1,-1]*=12
        z,_=features(t,copy,i[j:j+1])
        np.testing.assert_array_equal(z[:,0],f[:,j])
    q=np.zeros(len(i));pr=np.zeros(len(i));res=np.zeros((len(f),len(i)))
    ev=np.zeros(len(i),bool)
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e);ev|=te
        ref=fit(base[tr],y[tr]);q[te]=predict(base[te],ref);pr[te]=ref['prior']
        main=te&ok;train=tr&ok
        res[:,te]=q[te]
        for j in range(len(f)):
            xx=np.c_[base,10*f[j]]
            m=fit(xx[train],y[train])
            res[j,main]=predict(xx[main],m)
    assert ev.sum()==1826
    ye=y[ev];rh=(q[ev]>pr[ev])==ye;assert round(ba(ye,rh),6)==54.520562
    ye=y[ev];rh=(q[ev]>pr[ev])==ye;assert round(ba(ye,rh),6)==54.520562
    res=np.array([ba(ye,(p[ev]>pr[ev])==ye) for p in res])
    assert round(res[1],6)==51.800840 and round(res[0],6)==54.224546
    print('TWIN',ba(ye,rh),'real',res[0],'seed0',res[1])
    print('placebo quantiles',np.quantile(res[1:],[0,.1,.5,.9,1]))
    print('n above real, twin',sum(res[1:]>res[0]),sum(res[1:]>ba(ye,rh)))
    print('changes range',np.min(((f[1:]!=f[0]).any(2)&ev&ok).sum(1)),np.max(((f[1:]!=f[0]).any(2)&ev&ok).sum(1)))
if __name__=='__main__':run()
