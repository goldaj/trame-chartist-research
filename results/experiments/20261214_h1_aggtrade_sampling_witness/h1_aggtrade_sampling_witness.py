import numpy as np
from pathlib import Path
from datetime import datetime,timezone,timedelta
import json,sys,hashlib
def run(metrics,ref):
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    D=json.loads(metrics.read_text())
    date=[datetime.fromisoformat(x['date']).replace(tzinfo=timezone.utc) for x in D['sources']]
    assert len(date)==12 and {d.month for d in date}==set(range(1,13)) and all(d.year==2019 for d in date)
    with np.load(ref) as r:
        t=r['t'].astype('int64')-3600;p=r['cut']>r['prior'];y=r['y'].astype(bool)
    def rows(d):
        o=int(d.timestamp())+3600*np.arange(1,25)
        i=np.searchsorted(t,o)
        if (i==len(t)).any() or not np.array_equal(t[i],o):return None
        return np.array([y[i].sum(),(~y[i]).sum(),(p[i]&y[i]).sum(),(~p[i]&~y[i]).sum()])
    def ba(z):
        return .5*(z[...,2]/z[...,0]+z[...,3]/z[...,1])
    rng=np.random.default_rng(20261214)
    v=[];lists=[]
    for d in date:
        m=d.replace(day=1);options=[]
        v.append(rows(d))
        while m.month==d.month:
            if m.weekday()==d.weekday() and m!=d:
                row=rows(m)
                if row is not None:options.append(row)
            m+=timedelta(days=1)
        assert len(options)>=3
        lists.append(np.array(options))
    bench=float(ba(np.sum(v,axis=0)))
    assert abs(bench-D['local_cut'])<1e-12
    z=sum(a[rng.integers(len(a),size=4096)] for a in lists);w=ba(z)
    i=(t>=1546300800)&(t<1577836800)
    yr=np.array([(i&y).sum(),(i&~y).sum(),(i&y&p).sum(),(i&~y&~p).sum()])
    return dict(pilot_ba=bench,pilot_n=288,n_distinct_weekdays=len({d.weekday() for d in date}),year_ba=float(ba(yr)),
                q=np.quantile(w,[.025,.5,.975]).tolist(),n_ge_pilot=int((w>=bench).sum()),n_draw=len(w),
                candidate_days_by_month=[len(a) for a in lists])
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
