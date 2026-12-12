import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
import numpy as np

def replay(p, args):
    argv=sys.argv
    try:
        sys.argv=[str(p),*args]
        with contextlib.redirect_stdout(io.StringIO()):
            return runpy.run_path(str(p),run_name='__main__')
    finally:
        sys.argv=argv

def summary(y, directions):
    hit=np.asarray(directions)==y
    b,e,m=hit
    er=~b&e
    mr=~b&m
    eh=b&~e
    mh=b&~m
    masks=[~y,y]
    def per(mask):
        return [int((mask&c).sum()) for c in masks]
    def ba(h,keep):
        return float(np.mean([h[keep&c].mean() for c in masks]))
    keep=np.ones(len(y),bool)
    return dict(n=len(y),buckets=per(keep),baseline_errors=per(~b),
                erasure_repair=per(er),momentum_repair=per(mr),both_repair=per(er&mr),
                erasure_harm=per(eh),momentum_harm=per(mh),both_harm=per(eh&mh),
                oracle_erasure=ba(b|e,keep),oracle_momentum=ba(b|m,keep),
                oracle_union=ba(b|e|m,keep))

if __name__=='__main__':
    root=Path(__file__).parent
    twin,erasure,july,eth=sys.argv[1:]
    a=replay(root/'july_input.py',[twin,erasure,july,eth])
    b=replay(root/'mask_ablation.py',[twin,july,eth])
    j=b['sel']
    np.testing.assert_array_equal(a['days'],b['eligible'][j])
    np.testing.assert_array_equal(a['y'],b['y'][j])
    np.testing.assert_array_equal(a['q'],b['base'])
    np.testing.assert_array_equal(a['prior'],b['prior'])
    p=a['prior']; y=a['y']
    dirs=np.array([a['q']>p,a['pred'][1]>p,b['states']['actual'][1]])
    assert len(y)==183
    m=a['days'].astype('datetime64[s]').astype('datetime64[M]')
    print(json.dumps(dict(full=summary(y,dirs),drop_month={str(g):summary(y[m!=g],dirs[:,m!=g])['oracle_union'] for g in np.unique(m)}),sort_keys=True))
