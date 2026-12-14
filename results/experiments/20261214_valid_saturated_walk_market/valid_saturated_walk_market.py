from valid_two_barrier_reentry_market import load
from pathlib import Path
import numpy as np
import json,sys

def branch(S,K):
    n,m=S.shape
    lo=np.zeros(n,dtype=int);hi=np.full(n,K,dtype=int)
    when=np.zeros(n,dtype=int);at=lo.copy();tot=lo.copy();last_state=lo.copy()
    last_i=lo.copy()
    for i,x in enumerate(S.T,1):
        tot+=x
        lo=np.clip(lo+x,0,K);hi=np.clip(hi+x,0,K)
        new=(lo==hi)&(when==0)
        when[new]=i;at[new]=lo[new]
        border=(lo==hi)&((lo==0)|(lo==K))
        last_state[border]=lo[border];last_i[border]=i
    g=np.column_stack([np.zeros(n,dtype=int),np.cumsum(S,axis=1)])
    span=np.maximum.accumulate(g,axis=1)-np.minimum.accumulate(g,axis=1)
    first=(span>=K)
    assert np.array_equal(when,np.where(first.any(axis=1),first.argmax(axis=1),0))
    j=np.arange(n);wet=when>0
    exact=last_state+tot-g[j,last_i]
    simple=np.clip(at+tot-g[j,when],0,K)
    assert np.array_equal(exact[wet],lo[wet])
    return when,at,lo,simple

def run(filename):
    t,P=load(Path(filename),2021)
    assert len(t)==len(P)==8759
    assert (t.max()+1)*3600<1640995200
    out={};res={}
    for step in (1,5):
        S=np.sign(np.diff(P[:,step-1::step],prepend=0,axis=1)).astype(int)
        W,A,E,L=branch(S,4)
        wet=W>0
        out[step]=dict(n=len(W),fusion=int(wet.sum()),terminal_simple_diff=int((wet&(E!=L)).sum()),
                       final_neutral=int((wet&(E==2)).sum()),median_minute=float(np.median(W[wet])*step))
        res[step]=(W,A,E)
    F,A,X=res[1];G,B,Y=res[5];both=(F>0)&(G>0)
    out['paired']=dict(n=int(both.sum()),only_m1=int(((F>0)&(G==0)).sum()),only_m5=int(((G>0)&(F==0)).sum()),
                      different_fusion_sign=int((both&(A!=B)).sum()),
                      different_terminal=int((both&(X!=Y)).sum()),
                      opposite_terminal_sign=int((both&((X-2)*(Y-2)<0)).sum()))
    return out
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
