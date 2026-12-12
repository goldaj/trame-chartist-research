import contextlib,io,json,runpy,sys
from pathlib import Path
import numpy as np
from daily_input import DAY
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        a=runpy.run_path(str(Path(__file__).with_name('july_input.py')),run_name='__main__')
    y=a['y'];base=a['q'];fresh=a['pred'][1];prior=a['prior'];o=a['days']
    batch=a['batches'][1]
    active=np.array([i in batch for i in o])
    matched=np.array([i in batch and i-7*DAY in batch for i in o])
    drop=active&~matched
    new=np.where(matched,fresh,base)
    np.testing.assert_array_equal(new>prior,fresh>prior)
    f=(fresh-y)**2;n=(new-y)**2
    assert abs(f.mean()-.24969127288477877)<1e-12
    assert abs(n.mean()-.24954672469432124)<1e-12
    assert not np.any(n[~drop]!=f[~drop])
    print(json.dumps(dict(n=len(y),initially_no_block=int((~active).sum()),matched=int(matched.sum()),
        discarded=int(drop.sum()),decision_changes=int(np.count_nonzero((new>prior)!=(fresh>prior))),
        probabilities_changed=int(np.count_nonzero(abs(new-fresh)>1e-12)),
        mean_abs_probability_change_discarded=float(np.mean(abs(new[drop]-fresh[drop]))),
        brier_fresh=float(f.mean()),brier_masked=float(n.mean()),brier_delta=float((n-f).mean()),
        brier_fresh_discarded=float(f[drop].mean()),brier_masked_discarded=float(n[drop].mean()),
        discarded_better=int(np.count_nonzero(n[drop]<f[drop])),
        discarded_worse=int(np.count_nonzero(n[drop]>f[drop]))),sort_keys=True))
