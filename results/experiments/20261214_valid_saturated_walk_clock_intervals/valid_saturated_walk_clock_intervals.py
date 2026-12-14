from valid_saturated_walk_market import load,branch
import numpy as np
from pathlib import Path
import json,sys

def process(S,k=4):
    n,m=S.shape
    A=np.empty((n,m+1),dtype=np.int8);B=A.copy()
    A[:,0]=0;B[:,0]=k
    for j in range(m):
        A[:,j+1]=np.clip(A[:,j]+S[:,j],0,k)
        B[:,j+1]=np.clip(B[:,j]+S[:,j],0,k)
    return A,B

def run(file):
    _,P=load(Path(file),2021)
    S=np.sign(np.diff(P,prepend=0,axis=1)).astype('int8')
    F,_,_,_=branch(S,4)
    A,B=process(S);n=len(P)
    res={}
    for step in (5,15):
        a=np.zeros(n,dtype='int16');b=a+4;t=a.copy()
        for u in range(0,60,step):
            block=S[:,u:u+step]
            l,h=process(block);s=block.sum(axis=1)
            a=np.clip(a+s,l[:,-1],h[:,-1]);b=np.clip(b+s,l[:,-1],h[:,-1])
            assert np.array_equal(a,A[:,u+step]) and np.array_equal(b,B[:,u+step])
            t[(t==0)&(a==b)]=u+step
        assert np.array_equal(t>0,F>0)
        delay=t[F>0]-F[F>0]
        assert ((delay>=0)&(delay<step)).all()
        G,_,_,_=branch(np.sign(np.diff(P[:,step-1::step],prepend=0,axis=1)).astype('int8'),4)
        res[step]=dict(n=n,block_fusion=int((t>0).sum()),naive_fusion=int((G>0).sum()),
                       touches_exact_minute=int((delay==0).sum()),delay_min_hist=np.bincount(delay.astype(int),minlength=step).tolist(),
                       median_delay_min=float(np.median(delay)),max_delay_min=int(delay.max()))
    return res
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
