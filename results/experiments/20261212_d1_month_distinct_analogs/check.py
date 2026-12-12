from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci
from twin_input import daily,cohort,DAY,END,H,fit,predict,encode,read
from research.s3r_d1.analog import shapes
K=16
def distinct(order,group,k=K):
    _,i=np.unique(group[order],return_index=True)
    s=np.sort(i)[:k]
    assert len(s)==k and len(set(group[order[s]]))==k
    return order[s],s
def run():
    ix,j=distinct(np.array([1,0,2,3]),np.array([0,0,1,1]),2)
    assert ix.tolist()==[1,2] and j.tolist()==[0,2]
    end,a=read('H1',Path('input'),H);z=end<END;end,a=end[z],a[z]
    assert sha256(end.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1];base=encode(t,p,i,v)['additive']
    q=np.zeros(len(i));pr=np.zeros(len(i));res=np.zeros((3,len(i)))
    ev=np.zeros(len(i),bool);mc=[[] for _ in range(3)];furthest=[[] for _ in range(3)]
    d=shapes(np.diff(np.log(np.c_[p[i-1,-1],p[i]]),axis=1))[0]
    mt=target.astype('datetime64[s]').astype('datetime64[M]')
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),'s').astype(int));e=int(np.datetime64(str(yr+1),'s').astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e);ev|=te
        ref=fit(base[tr],y[tr]);q[te]=predict(base[te],ref);pr[te]=ref['prior']
        a=d[tr];b=d[te];sq=np.sum(b*b,axis=1)[:,None]+np.sum(a*a,axis=1)[None,:]-2*(b@a.T)
        near=np.argsort(np.maximum(0,np.round(sq,14)),axis=1,kind='stable')
        wh=mt[tr];targets=target[tr];lab=y[tr];bags=np.arange(len(a))%len(np.unique(wh))
        for g,ordr in zip(np.flatnonzero(te),near):
            month,rr=distinct(ordr,wh);bag,bb=distinct(ordr,bags)
            for k,(n,last) in enumerate([(ordr[:K],K-1),(month,rr[-1]),(bag,bb[-1])]):
                assert (targets[n]<target[g]-20*DAY).all()
                mc[k].append(len(set(wh[n])));furthest[k].append(last+1)
                res[k,g]=np.clip(q[g]+.25*(lab[n].mean()-pr[g]),0,1)
    assert ev.sum()==1826
    ye=y[ev];rh=(q[ev]>pr[ev])==ye;assert round(ba(ye,rh),6)==54.520562
    print('number of distinct months and max ranks median',list(map(np.median,mc)),list(map(np.median,furthest)))
    for name,p in [('TWIN',q),*zip(['plain','months','bags'],res)]:
        hit=(p[ev]>pr[ev])==ye;d=hit.astype(int)-rh
        print(name,ba(ye,hit),float(np.mean((p[ev]-ye)**2)),int((d==1).sum()),int((d==-1).sum()),ci(ye,d,target[ev]))
    d=((res[1,ev]>pr[ev])==ye).astype(int)-((res[0,ev]>pr[ev])==ye).astype(int)
    print('months plain',sum(d!=0),ci(ye,d,target[ev]))
if __name__=='__main__':run()
