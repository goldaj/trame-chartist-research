from h1_clock_threshold_ceiling import prepare,maximum
import numpy as np
from pathlib import Path
import hashlib,json

def run(f):
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as z:
        o=z['t'].astype('int64')-3600
        m=(o>=1483228800)&(o<1577836800)
        t=o[m];p=(z['cut']-z['prior'])[m];y=z['y'][m].astype(bool)
    assert len(t)==26280 and np.array_equal(t,np.arange(1483228800,1577836800,3600))
    day=(t-t[0])//86400;year=day//365;hour=(t//3600)%24
    week=year*53+day%365//7
    actual=maximum(prepare(p,[year*24+hour]),y)[0]
    rotated=maximum(prepare(p,[year*24+(hour+5)%24]),y)[0]
    assert abs(actual-rotated)<1e-12
    annual=maximum(prepare(p,[year]),y)[0]
    rng=np.random.default_rng(20261214)
    out=dict(n=len(t),annual=annual,actual=actual)
    for name,g in [('day',day),('week',week)]:
        scores=[]
        for _ in range(128):
            h2=(hour+rng.integers(0,24,g.max()+1)[g])%24
            assert np.array_equal(np.bincount(year*24+h2),np.bincount(year*24+hour))
            scores.append(maximum(prepare(p,[year*24+h2]),y)[0])
        out[name]=dict(q=np.quantile(scores,[.025,.5,.975]).tolist(),n_ge_actual=int(sum(s>=actual for s in scores)))
    return out
if __name__=='__main__':print(json.dumps(run('exotic54/private_predictions.npz'),indent=2))
