from pathlib import Path
from hashlib import sha256
import numpy as np
from m1_input import get,stamp,H
from order_helper import ba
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
    outputs=[[],[]];nall=0;okall=[]
    for mo in MONTHS:
        _,mp=minutes(Path('binance_minute_5'),mo,False)
        _,hp=load_month(Path('crossvenue02'),mo,False)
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
    for label,ar in zip(('Bitstamp','Binance'),outputs):
        take,m,h,z=[np.concatenate(x,axis=0) for x in zip(*ar)]
        yy=h[:,1]>h[:,0]
        if label=='Bitstamp':np.testing.assert_array_equal(yy,y[take])
        ypath=2*yy.astype(int)-1
        g=(q[take]>p[take])==yy;a=(qc[take]>p[take])==yy;delta=g.astype(int)-a
        print(label,'full, cens',ba(yy,g),ba(yy,a),'overall CI',bstrap(yy,delta,t[take]).tolist())
        for n,start in [('native',h[:,0]),('median',m)]:
            final=np.sign(h[:,1]-start)
            path=np.sign(z-start[:,None])
            eq=(final==0)|(path==0).any(1)
            disag=(~eq)&(final!=ypath)
            same=(~eq)&(~disag)
            stay=same&(path==ypath[:,None]).all(1)
            for name,v in [('hang',stay),('rest',same&~stay),('opposed',disag),('equal',eq)]:
                d=v*delta
                print(n,name,int(sum(v)),50*(d[yy].mean()+d[~yy].mean()),int(sum(d==1)),int(sum(d==-1)),bstrap(yy,d,t[take]).tolist())
if __name__=='__main__':run()
