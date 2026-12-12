from pathlib import Path
from hashlib import sha256
import numpy as np
from imp_input import imp
from twin_input import daily,cohort,END,H,encode,read
TOL=1e-12
def run():
    ht,h=read('H1',Path('input'),H);z=ht<END;ht,h=ht[z],h[z]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(ht-H,h[:,3]);tv,v=daily(ht-H,h[:,4]);np.testing.assert_equal(t,tv)
    i=cohort(t);target=t[i+1]
    i=i[target>=int(np.datetime64('2017','s').astype(int))]
    assert len(i)==1826 and np.all(t[i+1]<END)
    modes=('continue','mirror','median')
    b=encode(t,p,i,v)['additive']
    q=v.copy();x=p.copy()
    changes=np.zeros((4,4),int)
    for k,j in enumerate(i):
        ix=i[k:k+1];before=b[k]
        ref=[imp(p,ix,v,b[k:k+1],m)[0] for m in modes]
        for n in range(4):
            if n==0:x[j,-3:]*=17;q[j,-3:]*=8
            if n==1:x[j,-3:]*=.12;q[j,-3:]*=.04
            if n==2:x[j+1,-1]*=17;q[j+1,-1]*=8
            if n==3:x[j-1,-1]*=17;q[j-1,-1]*=8
            bb=encode(t,x,ix,q)['additive']
            changes[n,0]+=np.max(abs(bb[0]-before))>TOL
            for z,m in enumerate(modes):
                b1=imp(x,ix,q,bb,m)[0]
                changes[n,z+1]+=np.max(abs(b1-ref[z]))>TOL
            x[j-1:j+2]=p[j-1:j+2];q[j-1:j+2]=v[j-1:j+2]
    print('rows',len(i),'changes full and early',changes.tolist())
    assert (changes[:3,1:]==0).all() and (changes[3,1:]>0).all()
if __name__=='__main__':run()
