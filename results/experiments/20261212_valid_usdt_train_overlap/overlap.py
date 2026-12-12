import json
from pathlib import Path
import numpy as np

def overlap(y,q,a,b,p):
    base=q>p; long=a>p; short=b>p
    A=(base!=y)
    def by_class(mask):
        return [int((mask&(y==c)).sum()) for c in (0,1)]
    def BA(pred):
        return sum(float((pred[y==c]==c).mean())/2 for c in (0,1))
    u=long!=base;v=short!=base
    assert np.array_equal(u&v, (long==short)&(long!=base))
    def partition(g):
        return dict(both=by_class(g&u&v),long_only=by_class(g&u&~v),short_only=by_class(g&~u&v),union=by_class(g&(u|v)))
    return dict(n=by_class(np.ones(len(y),bool)),fix=partition(A),harm=partition(~A),
        BA=dict(base=BA(base),unanimity=BA(np.where(u&v,long,base)),oracle=BA(np.where(A&(u|v),y,base))))

if __name__=='__main__':
    source=Path('check.py').read_text()
    before='            report[str(year)][\'short\']=score'
    assert source.count(before)==1
    source=source.replace(before,"            report['overlap']=overlap(y[va],q,a1[3],b1[3],pri)\n"+before)
    exec(compile(source,'check.py','exec'),dict(__name__='__main__',overlap=overlap))
