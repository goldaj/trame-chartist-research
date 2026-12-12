import json
from pathlib import Path
import numpy as np

def audit(y,pri,Q,k,dur,ok):
    mask=ok&(dur>24)
    y=y[mask];pri=pri[mask];k=k[mask]
    arms=[x[mask] for x in Q]
    inds=np.unique(k)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    result={}
    for j,key in ((0,'CUT'),(1,'calendar')):
        h=(arms[4]>pri)==y; b=(arms[j]>pri)==y
        d=h.astype(int)-b
        def ba(m):
            return float(.5*(d[m&y].mean()+d[m&~y].mean()))
        contributions=[(float(w[k==v]@d[k==v]),int(v)) for v in inds]
        top=[v for c,v in sorted(contributions,reverse=True)[:3] if c>0]
        lo=[ba(k!=v) for v in inds]
        result[key]=dict(sessions=len(inds), changed=int((d!=0).sum()),
            sessions_changed=sum(bool((d[k==v]!=0).any()) for v in inds),
            full=ba(np.ones(len(y),bool)),loo=[min(lo),max(lo)],
            without_top3=ba(~np.isin(k,top)),top3_balanced_sum=sum(c for c,v in contributions if v in top),
            net_positive=sum(c>0 for c,v in contributions),net_negative=sum(c<0 for c,v in contributions))
    print(json.dumps(result))

if __name__=='__main__':
    source=Path('../tmp-h1-arcaduration/check.py').read_text()
    before='    by={}'
    assert source.count(before)==1
    source=source.replace(before,"    audit(y,pri,Q,k,dur,ok)\n"+before)
    exec(compile(source,'check.py','exec'),dict(__name__='__main__',audit=audit))
