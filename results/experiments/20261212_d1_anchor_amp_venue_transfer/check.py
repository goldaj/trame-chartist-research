from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci,END,H
from twin_input import read,daily,cohort
from research.s3r_exotic.binance_full import load_month
def run():
    ht,h=read('H1',Path('input'),H);z=ht<END;ht,h=ht[z],h[z]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(ht-H,h[:,3]);i=cohort(t);i=i[t[i+1]>=np.datetime64('2017','s').astype(int)]
    d=t[i+1];o=t[i];y=p[i+1,-1]>p[i,-1]
    path=Path('daily39/private_predictions.npz')
    assert sha256(path.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    assert len(d)==1826 and (d<END).all()
    with np.load(path) as a:
        np.testing.assert_array_equal(a['t'],d);np.testing.assert_array_equal(a['y'],y)
        full=a['additive']>a['prior'];short=a['hours3']>a['prior']
    b={};months=np.arange(np.datetime64('2017-08'),np.datetime64('2022-01'),dtype='datetime64[M]')
    manifest=sha256()
    for m in months:
        h,rows=load_month(Path('crossvenue02'),str(m),False)
        manifest.update((str(m)+':'+h['sha256']+'\n').encode())
        b.update((a,v) for a,v in rows.items() if a<END)
    z=np.array([[b.get(tt-j*H,np.nan) for j in range(47,-1,-1)] for tt in d])
    m=np.isfinite(z).all(1)&np.isfinite(p[i]).all(1)&np.isfinite(p[i+1]).all(1)
    z=z[m];d=d[m];y=y[m];i=i[m];f,c=full[m],short[m]
    yb=z[:,-1]>z[:,23]
    print('months,digest,n,labels disagree',len(months),manifest.hexdigest(),len(d),int((y!=yb).sum()))
    assert len(d)==1533
    pos=i[:,None]+np.arange(-20,1)
    np.testing.assert_array_equal(np.diff(t[pos]),np.full((len(i),20),86400))
    earlier_a=p[pos,-1]
    earlier_b=np.array([[b.get(tt-j*86400,np.nan) for j in range(20,-1,-1)] for tt in t[i]])
    np.testing.assert_array_equal(earlier_b[:,-1],z[:,23])
    for name,l,history,tail,steps in [('bitstamp',y,earlier_a,p[i,-3:],p[i+1][:,[5,11,17,23]]),
                                       ('binance',yb,earlier_b,z[:,21:24],z[:,[29,35,41,47]])]:
        ranges=1e4*np.diff(np.log(history),axis=1)
        amplitude=abs(1e4*(np.log(steps[:,-1])-np.log(history[:,-1])))
        amp=np.digitize(amplitude/np.maximum(.25,np.median(abs(ranges),axis=1)),[.5,1.],right=True)
        amp=np.where(np.isfinite(ranges).all(1),amp,3)
        move=np.sign(steps-np.median(tail,axis=1)[:,None])
        known=(move!=0).all(1)&np.isfinite(move).all(1)
        kind=np.where(known,(move[:,-1]!=(2*l.astype(int)-1)).astype(int),2)
        v=(f==l).astype(int)-(c==l)
        print(name,ba(l,f==l),ba(l,c==l),ba(l,v),ci(l,v,d))
        s=0
        for k in range(4):
            for j in range(3):
                u=(amp==k)&(kind==j);w=v*u;point=ba(l,w);s+=point
                print(k,j,int(u.sum()),round(point,6),ci(l,w,d))
        np.testing.assert_allclose(s,ba(l,v),atol=1e-12)
if __name__=='__main__':run()
