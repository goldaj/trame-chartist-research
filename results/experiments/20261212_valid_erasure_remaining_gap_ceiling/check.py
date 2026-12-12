import runpy,io,contextlib,json
from pathlib import Path
import numpy as np
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        a=runpy.run_path(str(Path(__file__).with_name('july_input.py')),run_name='__main__')
    y=a['y'];g=a['pred'][1]>a['prior'];missing=~a['active'][1]
    h=g==y;w=np.where(y,.5/y.sum(),.5/(~y).sum())
    assert len(y)==183 and missing.sum()==4 and abs(w@h-.5703947368421054)<1e-12
    by=[int((missing&(y==k)).sum()) for k in (0,1)]
    err=[int((missing&~h&(y==k)).sum()) for k in (0,1)]
    score=float(w@h)
    highest=float(w@(h|missing))
    loose=score+4*max(w)
    assert highest<=loose<.60
    print(json.dumps(dict(score=score,oracle=highest,loose_ceiling=float(loose),
        by_class=by,repairs=err,remaining_to_60=.60-highest),sort_keys=True))
