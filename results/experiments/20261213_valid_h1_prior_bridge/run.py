from pathlib import Path
from hashlib import sha256
import json
import numpy as np
pa=Path('tmp-h1-cut-pre2017/a.npz')
pb=Path('exotic719/a/private_predictions.npz')
assert sha256(pb.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(pa) as a, np.load(pb) as b:
    h=sha256()
    for k in ('t','y','prior','cut'):
        h.update(k.encode());h.update(a[k].tobytes())
    assert h.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    t,u,v=np.intersect1d(a['t'],b['t_train'],return_indices=True)
    assert len(t)==25391 and t.max()<int(np.datetime64('2017','s').astype(int))
    assert np.array_equal(a['y'][u],b['y_train'][v])
    p0=a['prior'][u];p1=b['prior_train'][v]
    c=a['cut'][u]>p0
    out={}
    for k in ('ranks','block','typed','volume'):
        x=b[k][v]
        local=x>p1
        raw=x>p0
        port=(x-p1)>0
        assert np.array_equal(port,local)
        move=raw!=port
        out[k]=dict(flips=int(move.sum()),to_rise=int((move&raw).sum()),
            raw_disagreements=int(np.sum(raw!=c)),ported_disagreements=int(np.sum(port!=c)))
d=p0-p1
print(json.dumps(dict(n=len(t),min_diff_pp=100*d.min(),max_diff_pp=100*d.max(),median_diff_pp=100*np.median(d),
    months=np.unique(t.astype('datetime64[s]').astype('datetime64[M]')).size, arms=out),sort_keys=True))
