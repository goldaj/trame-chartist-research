from pathlib import Path
from hashlib import sha256
import numpy as np
from m1_input import get,stamp,H
from order_helper import ba,ci
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binancemark import minutes,load_month,time_month,next_month,MONTHS
def bstrap(y,d,t):
    g=t//86400; m=t.astype('datetime64[s]').astype('datetime64[M]')
    out=np.zeros((2000,4))
    rng=np.random.default_rng(20261212)
    for k in np.unique(m):
        days=np.unique(g[m==k])
        z=np.array([[sum((g==j)&y),sum((g==j)&~y),sum(d[(g==j)&y]),sum(d[(g==j)&~y])] for j in days])
        out+=z[rng.integers(len(z),size=(len(out),len(z)))].sum(1)
    return np.quantile(50*(out[:,2]/out[:,0]+out[:,3]/out[:,1]),[.025,.975])
def run():
    t,y,q,p,a=get();f=Path('exotic115/private_predictions.npz')
    assert sha256(f.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
    with np.load(f) as z:
        np.testing.assert_array_equal(z['t'],t);np.testing.assert_array_equal(z['y'],y)
        np.testing.assert_array_equal(z['cut'],q);np.testing.assert_array_equal(z['prior'],p)
        qc=z['min5']
    ht,hor=read('H1',Path('input'),H);z=ht<stamp(2022);ht,hor=ht[z],hor[z]
    assert sha256(ht.astype('<i8').tobytes()+hor.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    bm={};outputs=[[],[]];nall=0;okall=[]
    for mo in MONTHS:
        _,mp=minutes(Path('binance_minute_5'),mo,False)
        _,hp=load_month(Path('crossvenue02'),mo,False)
        prev=str(np.datetime64(mo,'M')-np.timedelta64(1,'M'))
        _,pre=load_month(Path('crossvenue02'),prev,False)
        bm.update(pre);bm.update(hp)
        lo,hi=time_month(mo),time_month(next_month(mo))
        take=np.flatnonzero((t>=lo+2*H)&(t<hi));target=t[take];o=target-H;nall+=len(take)
        oi=(o-stamp(2017))//60-1;zz=a[oi[:,None]+np.arange(-4,61),3]
        zzb=np.array([[mp.get(int(u+60*j),np.nan) for j in range(-4,61)] for u in o])
        wanted=np.c_[o,target];idx=np.searchsorted(ht,wanted)
        assert np.array_equal(ht[idx],wanted)
        hh=hor[idx,3];hb=np.array([[hp.get(int(x),np.nan) for x in wantedrow] for wantedrow in wanted])
        rows=[(zz,hh),(zzb,hb)]
        avail=np.ones(len(o),bool)
        for z,h in rows:
            avail&=np.isfinite(z).all(1)&np.isfinite(h).all(1)
            avail &= (abs(np.log(z[:,[4,-1]]/h))<=1e-4).all(1)
        okall.append(sum(avail))
        for ar,(z,h) in zip(outputs,rows):
            ar.append((take[avail],np.median(z[avail,:5],axis=1),h[avail],z[avail][:,[19,34,49]]))
    print('candidates',nall,'common_by_month',okall)
    bit={int(k):v for k,v in zip(ht,hor[:,3])}
    signs=[]
    for label,ar in zip(('Bitstamp','Binance'),outputs):
        take,m,h,z=[np.concatenate(x,axis=0) for x in zip(*ar)]
        yy=h[:,1]>h[:,0]
        if label=='Bitstamp':np.testing.assert_array_equal(yy,y[take])
        ypath=2*yy.astype(int)-1
        g=(q[take]>p[take])==yy;a=(qc[take]>p[take])==yy;delta=g.astype(int)-a
        print(label,'full, cens',ba(yy,g),ba(yy,a),'overall CI',bstrap(yy,delta,t[take]).tolist())
        assert len(take)==3573
        signs.append(yy)
        quote=bit if label=='Bitstamp' else bm
        wanted=t[take,None]-H*np.arange(21,-1,-1)
        prices=np.array([[quote.get(k,np.nan) for k in row] for row in wanted])
        np.testing.assert_array_equal(prices[:,-2:],h)
        ret=1e4*np.diff(np.log(prices))
        amp=np.digitize(abs(ret[:,-1])/np.maximum(.25,np.median(abs(ret[:,:20]),axis=1)),[.5,1.],right=True)
        amp=np.where(np.isfinite(ret).all(1),amp,3)
        final=np.sign(h[:,1]-m);path=np.sign(z-m[:,None])
        eq=(final==0)|(path==0).any(1)
        kind=np.where(eq,2,(final!=ypath).astype(int))
        tt=t[take];month=tt.astype('datetime64[s]').astype('datetime64[M]')
        check=0.
        for i in range(4):
            for j in range(3):
                u=(amp==i)&(kind==j);v=delta*u;point=ba(yy,v);check+=point
                print('cell',i,j,int(sum(u)),round(point,6),ci(yy,v,tt),
                    [round(ba(yy[month!=k],v[month!=k]),6) for k in np.unique(month)])
        np.testing.assert_allclose(check,ba(yy,delta),atol=1e-12)
    print('native target conflicts',int(sum(signs[0]!=signs[1])))
if __name__=='__main__':run()
