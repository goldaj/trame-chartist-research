from valid_gold_numeraire_area import load,area,emit
from pathlib import Path
import numpy as np,json,sys
def run(dirs):
    GS=[load(x,dirs) for x in ('BTCUSDT','ETHUSDT','PAXGUSDT')]
    T=set.intersection(*(set(g) for g in GS))
    W=[k for k in sorted(T) if all(k-i*3600 in T for i in range(7))]
    P=np.log(np.asarray([[[g[k-h*3600] for h in range(6,-1,-1)] for k in W] for g in GS]))*1e4
    A,B,C=np.diff(P,axis=2);X=A-C;Y=B-C
    exact=area(X,Y)
    X2=X.reshape(-1,3,2);Y2=Y.reshape(-1,3,2)
    outer=area(X2.sum(axis=2),Y2.sum(axis=2))
    inc=X2[:,:,0]*Y2[:,:,1]-Y2[:,:,0]*X2[:,:,1]
    end=outer+np.cumsum(inc,axis=1)
    assert np.allclose(end,exact[:,1::2],rtol=0,atol=1e-8)
    out={}
    for q in (400,1600):
        t,s=emit(exact,q)
        def compare(p):
            k,r=emit(p,q);k*=2
            both=(t>0)&(k>0)
            return dict(emits=int((k>0).sum()),omitted=int(((t>0)&(k==0)).sum()),new=int(((t==0)&(k>0)).sum()),both=int(both.sum()),
                        sign_diff=int((both&(s!=r)).sum()),late=int((both&(k>t)).sum()),early=int((both&(k<t)).sum()),same_time_sign=int((both&(s==r)&(k==t)).sum()))
        out[str(q)]=dict(fine=int((t>0).sum()),exact_boundary=compare(end),coarse_only=compare(outer))
        assert not out[str(q)]['exact_boundary']['new'] and not out[str(q)]['exact_boundary']['early']
    return dict(n=len(W),numeric_error=float(np.max(np.abs(end-exact[:,1::2]))),thresholds=out)
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
