from pathlib import Path
from hashlib import sha256
import json
import numpy as np
P='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
if __name__=='__main__':
    f=Path('exotic54/private_predictions.npz')
    assert sha256(f.read_bytes()).hexdigest()==P
    with np.load(f) as d:t,y,prior,q=(d[k] for k in ('t','y','prior','cut'))
    y=np.asarray(y,dtype=bool);h=(q>prior)==y
    assert len(y)==43800 and t.max()<1640995200
    before=(t-3601).astype('datetime64[s]')
    days=before.astype('datetime64[D]');months=days.astype('datetime64[M]')
    first=days==months.astype('datetime64[D]')
    starts=days>=np.datetime64('2019-04-01')
    post=days>=np.datetime64('2021-07-01')
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=float(w@h);assert abs(base-.5571427244616164)<1e-12
    res={}
    for name,g in [('free',starts&first),('free_postlot',post&first),('whole_postlot',post)]:
        err=g&~h
        res[name]=dict(hours=int(g.sum()),days=len(np.unique(days[g])),errors=int(err.sum()),
            nonup_errors=int((err&~y).sum()),up_errors=int((err&y).sum()),
            cohort_ratio=float(g.mean()),ceiling=float(w@(h|g)),gain=float(w@err))
    print(json.dumps(dict(metrics=res,baseline=base,monitor=len(y),sha256=P),sort_keys=True))
