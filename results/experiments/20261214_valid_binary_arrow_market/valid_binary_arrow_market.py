from valid_two_barrier_reentry_market import load
from gram_binary_arrow_boundary import punctuate
import numpy as np
from pathlib import Path
import json,sys
def lookup():
    C=np.empty((4096,2),dtype=int);N=np.empty(4096,dtype=int);E=np.empty(4096,dtype=bool)
    for i in range(4096):
        w=f'{i:012b}';s=punctuate(w)
        C[i]=s if s is not None else (0,0);N[i]=w.count('1');E[i]=w[:3]==w[-3:]
    return C,N,E
def run(f):
    t,P=load(Path(f),2021)
    C,N,E=lookup()
    rate=np.bincount(N,weights=C[:,0]>0,minlength=13)/np.bincount(N,minlength=13)
    R=np.diff(P,prepend=0,axis=1).reshape(-1,5,12)
    B=np.diff(P[:,4::5],prepend=0,axis=1)
    idx=lambda x:(x>0).astype(int)@(1<<np.arange(11,-1,-1))
    i=idx(R.reshape(-1,12));j=idx(B)
    def metric(k,sel):
        k=k[sel];a=C[k,0]>0
        return dict(n=len(k),emits=int(a.sum()),balanced_edges=int((a&E[k]).sum()),uniform_matched_expected=float(rate[N[k]].sum()),
                    by_sign=dict(pos=int((C[k,1]>0).sum()),neg=int((C[k,1]<0).sum())))
    month=(t*3600).astype('datetime64[s]').astype('datetime64[M]')
    out=dict(m5=metric(j,np.ones(len(j),bool)),m5_nozero=metric(j,(B!=0).all(axis=1)),
             m1_windows=metric(i,np.ones(len(i),bool)),
             m1_nozero=metric(i,(R.reshape(-1,12)!=0).all(axis=1)),
             m1_any_hour=int((C[i,0].reshape(-1,5)>0).any(axis=1).sum()),
             m5_by_month={str(m):int(((C[j,0]>0)&(month==m)).sum()) for m in np.unique(month)})
    return out
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
