from pathlib import Path
from hashlib import sha256
import numpy as np
from m1_input import get,stamp,H
from order_helper import ba,ci
from research.token_grammar.wickchoir import read
def inspect(mode,anchor,z,ok,y,delta,t):
    true=(2*y.astype(int)-1)
    jump=np.sign(z[:,-1]-anchor)
    signs=np.sign(z[:,:3]-anchor[:,None])
    zero=ok&((jump==0)|(signs==0).any(1))
    stable=ok&~zero&(jump==true)&(signs==true[:,None]).all(1)
    wrong=ok&~zero&(jump!=true)
    others=ok&~zero&~stable&~wrong
    out=[]
    for label,m in [('sustained',stable),('nonsustained',others),('group sign differs at end',wrong),('equalities',zero),('metadata excluded',~ok)]:
        cnt=sum(m);d=m*delta
        con=50*(d[y].mean()+d[~y].mean())
        print(mode,label,cnt,con,int(sum(d==1)),int(sum(d==-1)),ci(y,d,t))
        out.append(m)
    np.testing.assert_array_equal(np.sum(out,axis=0),np.ones(len(t)))
def run():
    t,y,q,p,a=get();ev=t>=stamp(2017);t,y,q,p=t[ev],y[ev],q[ev],p[ev]
    arch=Path('exotic115/private_predictions.npz')
    assert sha256(arch.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
    with np.load(arch) as n:
        np.testing.assert_array_equal(n['t'][ev],t);np.testing.assert_array_equal(n['y'][ev],y)
        np.testing.assert_array_equal(n['cut'][ev],q);np.testing.assert_array_equal(n['prior'][ev],p)
        qc=n['min5'][ev]
    print('ties',int(sum(q==p)),int(sum(qc==p)))
    full=(q>p)==y; cens=(qc>p)==y;d=full.astype(int)-cens
    ht,k=read('H1',Path('input'),H);z=ht<stamp(2022);ht,k=ht[z],k[z]
    assert sha256(ht.astype('<i8').tobytes()+k.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    ends=t[:,None]-np.array([H,0])
    inds=np.clip(np.searchsorted(ht,ends),0,len(ht)-1)
    orig=t-H;nx=(orig-stamp(2017))//60-1
    inbounds=(nx>=4)&(nx+60<len(a))
    # all 60 minute closes and the previous 5 closes must be finite.
    zz=a[np.clip(nx[:,None]+np.arange(-4,61),0,len(a)-1),3]
    present=inbounds&np.isfinite(zz).all(1)&(ht[inds]==ends).all(1)
    with np.errstate(divide='ignore',invalid='ignore'):
        outside=np.any(abs(np.log(zz[:,[4,-1]]/k[inds,3]))>.0001,axis=1)
    ok=present&~outside
    print('all,missing,endpoint diff',len(t),sum(~present),sum(present&outside),'full,censored',ba(y,full),ba(y,cens))
    z=zz[:,[19,34,49,64]]
    inspect('close',k[inds[:,0],3],z,ok,y,d,t)
    inspect('median',np.median(zz[:,:5],axis=1),z,ok,y,d,t)
if __name__=='__main__':run()
