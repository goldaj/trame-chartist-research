import contextlib,io,json,runpy,sys
from pathlib import Path
import numpy as np
from point_input import bump,expit,logit
from daily_input import bootstrap,DAY
from fallback_input import stats
if __name__=='__main__':
    source=Path(__file__).with_name('july_input.py')
    with contextlib.redirect_stdout(io.StringIO()):
        a=runpy.run_path(str(source),run_name='__main__')
    q=a['q'];y=a['y'];prior=a['prior'];d=a['days']
    batch=a['batches'][1];dev=a['dev'];p=a['p'];ix=a['z']
    assert len(d)==183 and len(batch)==179
    reported=a['pred'][1]
    result={}
    for lag in (7,1):
        fresh=q.copy();past=q.copy()
        admitted=np.array([o in batch and o-lag*DAY in batch for o in d])
        for j in np.flatnonzero(admitted):
            o=d[j]; i=ix[j]
            m=np.log(p[i,-1]/p[i-1,-1])
            assert o-lag*DAY<o
            f0=[m,*batch[o][1]]
            f1=[m,*batch[o-lag*DAY][1]]
            fresh[j]=expit(logit(q[j])+bump(f0,dev))
            past[j]=expit(logit(q[j])+bump(f1,dev))
        np.testing.assert_array_equal(reported[admitted],fresh[admitted])
        np.testing.assert_array_equal(fresh[~admitted],past[~admitted])
        sets={}
        for label,s in [('all',np.ones(len(d),bool)),('common',admitted)]:
            k,b=bootstrap(d[s]+DAY,y[s],prior[s],[q[s],fresh[s],past[s],fresh[s],past[s]])
            sets[label]=dict(n=int(s.sum()),months=k,
              fresh=stats(y[s],fresh[s],q[s],prior[s]),past=stats(y[s],past[s],q[s],prior[s]),
              delta_ci=b[4],directions_changed=int(np.count_nonzero((fresh[s]>prior[s])!=(past[s]>prior[s]))))
        result[lag]=sets
    print(json.dumps(result,sort_keys=True))
