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
    week=(t[i]//DAY+1)//7
    shifts=[np.zeros(len(i),int),np.ones(len(i),int),1+week%6]
    ans=[]
    for shift in shifts:
        a=np.take_along_axis(x,34-np.array([6,13,20,27])[None,:]-shift[:,None],axis=1)
        ans.append(np.c_[a.mean(1),(a[:,:2].sum(1)-a[:,2:].sum(1))/2])
    return np.array(ans),ok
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
            m=fit(xx[train],y[train])
            res[j,main]=predict(xx[main],m)
    assert ev.sum()==1826
    ye=y[ev];rh=(q[ev]>pr[ev])==ye;assert round(ba(ye,rh),6)==54.520562
    print('sample',ev.sum(),(ok&ev).sum(),'calendar witness differences',int(((f[0,:,1]!=f[2,:,1])&ev&ok).sum()))
    for name,p in [('TWIN',q),*zip(['phase','previous','varying'],res)]:
        hit=(p[ev]>pr[ev])==ye;d=hit.astype(int)-rh
        print(name,ba(ye,hit),float(np.mean((p[ev]-ye)**2)),int((d==1).sum()),int((d==-1).sum()),ci(ye,d,target[ev]))
if __name__=='__main__':run()
