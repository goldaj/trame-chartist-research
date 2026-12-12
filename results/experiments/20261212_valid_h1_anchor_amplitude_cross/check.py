from pathlib import Path
from hashlib import sha256
import numpy as np
from m1_input import get,stamp,H
from order_helper import ba,ci
from research.token_grammar.wickchoir import read
from research.s3r_exotic.contribution import groups
def go():
    t,y,q,p,a=get();k=t>=stamp(2017);t,y,q,p=t[k],y[k].astype(bool),q[k],p[k]
    path=Path('exotic115/private_predictions.npz')
    assert sha256(path.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
    with np.load(path) as n:
        for name,value in [('t',t),('y',y),('cut',q),('prior',p)]:np.testing.assert_array_equal(n[name][k],value)
        g=n['min5'][k]
    ht,b=read('H1',Path('input'),H);m=ht<stamp(2022);ht,b=ht[m],b[m]
    assert sha256(ht.astype('<i8').tobytes()+b.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    amp,labels=groups(t,ht-H,b[:,3]);np.testing.assert_array_equal(y,labels)
    ends=t[:,None]-np.array([H,0]);pos=np.clip(np.searchsorted(ht,ends),0,len(ht)-1)
    orig=t-H;nx=(orig-stamp(2017))//60-1
    v=a[np.clip(nx[:,None]+np.arange(-4,61),0,len(a)-1),3]
    present=(nx>=4)&(nx+60<len(a))&np.isfinite(v).all(1)&(ht[pos]==ends).all(1)
    with np.errstate(divide='ignore',invalid='ignore'):
        outside=np.any(abs(np.log(v[:,[4,-1]]/b[pos,3]))>.0001,axis=1)
    anchor=np.median(v[:,:5],axis=1)
    z=v[:,[19,34,49,64]];jd=np.sign(z[:,-1]-anchor)
    known=present&~outside&~(np.sign(z[:,:3]-anchor[:,None])==0).any(1)&(jd!=0)
    flip=known&(jd!=(2*y.astype(int)-1))
    kind=np.where(known,flip.astype(int),2)
    d=((q>p)==y).astype(int)-((g>p)==y)
    print('total',len(t),ba(y,d),'flip',int(sum(flip)),ba(y,d*flip),'amp',np.bincount(amp),[ba(y,d*(amp==i)) for i in range(3)])
    assert int(sum(flip))==2250 and len(t)==43800
    np.testing.assert_array_equal(np.bincount(amp),[12036,10036,21728])
    s=0
    for i in range(3):
        for j in range(3):
            m=(i==amp)&(j==kind);v=m*d;x=ba(y,v);s+=x
            print(i,j,int(sum(m)),int(sum(v==1)),int(sum(v==-1)),round(x,6),ci(y,v,t))
    np.testing.assert_allclose(s,ba(y,d),atol=1e-12)
if __name__=='__main__':go()
