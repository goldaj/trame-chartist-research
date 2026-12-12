from pathlib import Path
from hashlib import sha256
import numpy as np
from order_helper import ba,ci
from twin_input import daily,cohort,H,END,read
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
    ht,h=read('H1',Path('input'),H);z=ht<END;ht,h=ht[z],h[z]
    assert sha256(ht.astype('<i8').tobytes()+h.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,p=daily(ht-H,h[:,3]);i=cohort(t)
    stamp=int(np.datetime64('2017','s').astype(int))
    i=i[t[i+1]>=stamp];d=t[i+1];y=p[i+1,-1]>p[i,-1]
    arch=Path('daily39/private_predictions.npz')
    assert sha256(arch.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(arch) as n:
        np.testing.assert_array_equal(n['t'],d);np.testing.assert_array_equal(n['y'],y)
        q,c,pr=[n[k] for k in ('additive','hours3','prior')]
    full=(q>pr)==y;cens=(c>pr)==y
    assert len(d)==1826 and np.all(d<END)
    print('full,censored',ba(y,full),ba(y,cens))
    z=p[i+1][:,[5,11,17,23]]
    ok=np.isfinite(z).all(1)&np.isfinite(p[i,-3:]).all(1)
    inspect('close',p[i,-1],z,ok,y,full.astype(int)-cens,d)
    inspect('median',np.median(p[i,-3:],axis=1),z,ok,y,full.astype(int)-cens,d)
if __name__=='__main__':run()
