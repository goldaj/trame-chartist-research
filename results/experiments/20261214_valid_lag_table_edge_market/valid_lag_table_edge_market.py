from valid_gold_numeraire_area import load
from pathlib import Path
import numpy as np,json,sys
def run(dirs):
    L=[load(k,dirs) for k in ('BTCUSDT','PAXGUSDT')]
    T=set(L[0])&set(L[1])
    W=[k for k in sorted(T) if all(k-h*3600 in T for h in range(9))]
    P=np.array([[[g[k-h*3600] for h in range(8,-1,-1)] for k in W] for g in L])
    R=np.diff(P,axis=2);X,Y=(R>0).astype(int);nozero=(R!=0).all(axis=(0,2))
    t=np.zeros(len(W),dtype=int);a=t.copy();s=t.copy();r=t.copy()
    equal=0
    for h in range(5,9):
        x,y=X[:,:h],Y[:,:h];m=h-1
        f=x[:,:-1];g=y[:,1:];j=x[:,1:];k=y[:,:-1]
        A=(f*g-j*k).sum(axis=1)
        def det(X,Y):
            n11=(X*Y).sum(axis=1);n10=(X*(1-Y)).sum(axis=1)
            n01=((1-X)*Y).sum(axis=1);n00=((1-X)*(1-Y)).sum(axis=1)
            return n11*n00-n10*n01
        D=det(f,g)-det(j,k)
        E=f.sum(axis=1)*g.sum(axis=1)-j.sum(axis=1)*k.sum(axis=1)
        assert np.array_equal(D,m*A-E)
        same=(x[:,0]==x[:,-1])&(y[:,0]==y[:,-1])
        assert np.array_equal(D[same],m*A[same])
        equal+=int(same.sum())
        u=(t==0)&(np.abs(D)>=m);v=(a==0)&(np.abs(A)>0)
        t[u]=h;s[u]=np.sign(D[u]);a[v]=h;r[v]=np.sign(A[v])
    def stats(sel):
        both=(t>0)&(a>0)&sel
        return dict(n=int(sel.sum()),det_only=int((sel&(t>0)&(a==0)).sum()),
                    area_only=int((sel&(t==0)&(a>0)).sum()),both=int(both.sum()),
                    clock_diff=int((both&(t!=a)).sum()),sign_diff=int((both&(s!=r)).sum()))
    return dict(all=stats(np.ones(len(W),bool)),nozero=stats(nozero),same_edges_prefixes=equal)
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
