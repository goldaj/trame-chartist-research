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
    yb=z[:,-1]>z[:,23];flip=(p[i+1,-1]>np.median(p[i,-3:],axis=1))!=y
    flip_b=(z[:,-1]>np.median(z[:,21:24],axis=1))!=yb
    print('months,digest,n,labels disagree',len(months),manifest.hexdigest(),len(d),int((y!=yb).sum()))
    for name,l,fl in [('bitstamp',y,flip),('binance',yb,flip_b)]:
        v=(f==l).astype(int)-(c==l)
        print(name,ba(l,f==l),ba(l,c==l),ba(l,v),ci(l,v,d))
        for nm,ii in [('any native flip',fl),('both origins flip',flip&flip_b),('no origin flips',~(flip|flip_b))]:
            w=v*ii;print(nm,int(ii.sum()),ba(l,w),ci(l,w,d),int((w==1).sum()),int((w==-1).sum()))
if __name__=='__main__':run()
