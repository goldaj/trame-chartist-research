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
    assert int(sum(flip))==2250 and len(t)==43800
    high=(amp==2)&(kind==0)
    assert int(sum(high))==21594
    finish=np.median(v[:,-5:],axis=1)
    exact0=b[pos[:,0],3];exact1=b[pos[:,1],3]
    assert np.array_equal(exact1>exact0,y)
    pair=(q>p,g>p);supported=present&~outside
    yr=(t-H).astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    print("origin years/counts",np.unique(yr,return_counts=True))
    for name,l in [('exact',y),('both median',finish>anchor)]:
        delta=(pair[0]==l).astype(int)-(pair[1]==l)
        for tag,k in [('matched',supported),('large stable',high)]:
            d=delta*k
            full=ba(y,d)
            print(name,tag,'n',k.sum(),'total',full)
            for year in sorted(set(yr)):
                o=yr==year
                c=ba(y,d*o)
                print(year,int(sum(k&o)),float(c),float(ba(y[~o],d[~o])),float(c/full))
if __name__=='__main__':go()
