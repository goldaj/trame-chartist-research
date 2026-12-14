from datetime import datetime
import numpy as np,json
from pathlib import Path
import hashlib
def run():
    f=Path('exotic54/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as D:
        t=D['t'].astype('int64')-3600;p=D['cut']>D['prior'];y=D['y'].astype(bool)
    assert len(t)==43800 and (t+3600).max()<1640995200
    clocks=[int(datetime.fromisoformat(x+'+00:00').timestamp()) for x in ('2020-04-15T20:00:00','2020-05-15T20:00:00','2020-06-16T00:00:00')]
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    miss=p!=y;base=float(w[~miss].sum())
    out=dict(reference=base,distinct_releases=len(clocks),by_clock={})
    for disp in (0,-7,7):
        X=[a+disp*86400 for a in clocks]
        def stat(mask):
            bad=mask&miss
            return dict(n=int(mask.sum()),errors=int(bad.sum()),global_oracle=base+float(w[bad].sum()),
                        errors_per_class=np.bincount(y[bad].astype(int),minlength=2).tolist())
        out['by_clock'][disp]={}
        for h in (24,168):
            m=np.logical_or.reduce([(t>=v)&(t<v+h*3600) for v in X])
            out['by_clock'][disp][h]=stat(m)
        out['by_clock'][disp]['held']=stat((t>=X[0])&(t<X[-1]+168*3600))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
