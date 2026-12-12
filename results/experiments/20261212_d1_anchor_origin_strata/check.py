from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci
from twin_input import daily,cohort,H,END,read
def ts(y): return np.datetime64(str(y),'s').astype(int)
def go():
    ht,h=read('H1',Path('input'),H);z=ht<END;ht,h=ht[z],h[z]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(ht-H,h[:,3]);i=cohort(t);i=i[t[i+1]>=ts(2017)]
    d=t[i+1];y=p[i+1,-1]>p[i,-1];a=Path('daily39/private_predictions.npz')
    assert sha256(a.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    assert len(d)==1826 and np.all(d<END)
    with np.load(a) as n:
        np.testing.assert_array_equal(n['t'],d);np.testing.assert_array_equal(n['y'],y)
        full=n['additive']>n['prior'];short=n['hours3']>n['prior']
    med=np.median(p[:,-3:],axis=1)
    gap=np.abs(np.log(p[:,-1]/med))
    train=(t>=ts(2012))&(t<ts(2017))&np.isfinite(p).all(1)&np.isfinite(gap)
    cut=np.quantile(gap[train],[.5,.75,.9])
    dif=(full==y).astype(int)-(short==y)
    flips=(p[i+1,-1]>med[i])!=y
    print('train',int(train.sum()),'cuts bp',cut*10000,'total',ba(y,dif), 'paired CI',ci(y,dif,d))
    delays=t[i]-7*86400
    ii=np.searchsorted(t,delays);assert (ii<len(t)).all()
    for vals in (gap[i],np.where(t[ii]==delays,gap[ii],np.nan)):
        bins=np.where(np.isfinite(vals),np.searchsorted(cut,vals,side='left'),4)
        checks=0
        for b in range(5):
            m=bins==b;v=dif*m;c=ba(y,v);checks+=c
            yr=[round(ba(y[k],v[k]),4) for a in range(2017,2022) if (k:=(d>=ts(a))&(d<ts(a+1))).any()]
            print(b,int(m.sum()),int((m&flips).sum()),round(c,6),[int(np.sum((v==s)&(y==k))) for k in (0,1) for s in (1,-1)],ci(y,v,d),yr)
        np.testing.assert_allclose(checks,ba(y,dif),atol=1e-12)
if __name__=='__main__': go()
