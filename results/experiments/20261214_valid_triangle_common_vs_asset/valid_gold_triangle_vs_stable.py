from valid_gold_numeraire_area import load,area,emit
from pathlib import Path
import numpy as np,json,sys
def run(dirs):
    GS=[load(x,dirs) for x in ('BTCUSDT','ETHUSDT','PAXGUSDT','USDCUSDT')]
    T=set.intersection(*(set(g) for g in GS))
    W=[k for k in sorted(T) if all(k-i*3600 in T for i in range(7))]
    P=np.log(np.asarray([[[g[k-h*3600] for h in range(6,-1,-1)] for k in W] for g in GS]))*1e4
    A,B,C,D=np.diff(P,axis=2)
    a=area(A-C,B-C);b=area((A-D)-(C-D),(B-D)-(C-D));c=area(A-D,B-D)
    assert np.allclose(a,b,rtol=0,atol=1e-8)
    def cmp(a,b,q):
        t,s=emit(a,q);u,r=emit(b,q);m=(t>0)&(u>0)
        return dict(first=int((t>0).sum()),second=int((u>0).sum()),both=int(m.sum()),same_signature=int((m&(t==u)&(s==r)).sum()),opposite=int((m&(s!=r)).sum()),time_changed=int((m&(t!=u)).sum()))
    result={}
    for q in (400,1600):
        result[str(q)]=dict(common=cmp(a,b,q),replace=cmp(a,c,q))
        assert result[str(q)]['common']['first']==result[str(q)]['common']['same_signature']
    return dict(n=len(W),max_numeric_copy_difference=float(np.max(np.abs(a-b))),thresholds=result)
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
