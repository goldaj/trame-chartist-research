from pathlib import Path
from hashlib import sha256
import numpy as np
from clock_guard import clock,audit
from order_helper import ba,ci
from research.token_grammar.wickchoir import read
END=1640995200
H=3600
def encode(w):
    hi,lo,c=w[:,:,1],w[:,:,2],w[:,:,3]
    assert hi.shape[1]==5
    pairs=(hi[:,1:4]<hi[:,:3])&(lo[:,1:4]>lo[:,:3])
    depth=np.cumprod(pairs[:,::-1],axis=1).sum(1)
    i=np.arange(len(w))
    anc=3-depth
    def sign(upper,lower):
        return (c[:,-1]>upper).astype(int)-(c[:,-1]<lower).astype(int)
    end=sign(hi[i,anc],lo[i,anc])
    last=sign(hi[:,3],lo[:,3])
    mid=sign(hi[:,2],lo[:,2])
    z=depth/3
    return depth,np.array([np.c_[z*end,z*last],np.c_[last,z*last],np.c_[z*mid,z*last]])
def run():
    case=np.zeros((2,5,5));case[:,:,1]=[6,5,4,3,7];case[:,:,2]=[0,1,1.5,2,0]
    case[:,:,3]=[2.5,2.5,2.5,2.5,5.5]
    case[1,0,1]=5.4
    depth,v=encode(case)
    assert np.array_equal(depth,[3,3]) and list(v[0,:,0])==[0,1]
    c,a=read('H1',Path('input'),H);z=c<END;c,a=c[z],a[z]
    assert sha256(c.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    p=Path('exotic54/private_predictions.npz')
    assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(p) as n:t,y,q,pr=[n[k] for k in ('t','y','cut','prior')]
    _,wanted=clock(t,step=H,n=4,publication_guard=1)
    pos=np.clip(np.searchsorted(c,wanted),0,len(c)-1)
    ok=(c[pos]==wanted).all(1);audit(t[ok],c[pos[ok]],1)
    depth,V=encode(a[pos]);fitok=ok&(depth>0)
    for j in np.flatnonzero(ok)[:25]:
        a1=a.copy();a1[np.searchsorted(c,t[j]-H),1:4]*=11
        np.testing.assert_array_equal(encode(a1[pos[j:j+1]])[1][:,0],V[:,j])
    ev=t>=int(np.datetime64('2018','s').astype(int));assert ev.sum()==35040
    print('admissible and nested',int((ev&ok).sum()),int((ev&fitok).sum()),np.bincount(depth[ev&ok]))
    print('different nested records vs simple and rolling',*((((V[0]!=V[k]).any(1))&ev&fitok).sum() for k in (1,2)))
    ye=y[ev];base=(q[ev]>=pr[ev])==ye
    for name,v in [('CUT',None),*zip(['ancestor','local','rolling2'],V)]:
        out=q.copy()
        if v is not None:
            for year in range(2018,2022):
                lo=int(np.datetime64(str(year),'s').astype(int));hi=int(np.datetime64(str(year+1),'s').astype(int))
                tr=(t<lo-20*86400)&fitok;te=(lo<=t)&(t<hi)&fitok
                assert tr.any()
                u=v[tr].mean(0);sd=np.maximum(v[tr].std(0),1e-8)
                A=(v[tr]-u)/sd
                beta=np.linalg.solve(A.T@A/len(A)+.1*np.eye(2),A.T@(y[tr]-q[tr])/len(A))
                out[te]=np.clip(q[te]+.25*((v[te]-u)/sd)@beta,0,1)
        p=out[ev];hit=(p>=pr[ev])==ye;d=hit.astype(int)-base
        print(name,ba(ye,hit),float(np.mean((p-ye)**2)),int((d==1).sum()),int((d==-1).sum()),ci(ye,d,t[ev]), 'oracle',ba(ye,hit|base))
if __name__=='__main__':run()
