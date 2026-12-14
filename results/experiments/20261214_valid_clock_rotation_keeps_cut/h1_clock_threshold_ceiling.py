import numpy as np,json,hashlib
from pathlib import Path

def prepare(p,g):
    jobs=[]
    for group in g:
        sets=[]
        for key in np.unique(group):
            i=np.flatnonzero(group==key)
            ix=i[np.argsort(p[i],kind='stable')]
            end=np.r_[p[ix][1:]!=p[ix][:-1],True]
            sets.append((ix,end))
        jobs.append(sets)
    return jobs
def maximum(jobs,y):
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    v=np.where(y,-w,w)
    return [.5+sum(max(0.,np.cumsum(v[i])[e].max()) for i,e in sets) for sets in jobs]

def run(f):
    assert maximum(prepare(np.array([1.,1.]),[np.zeros(2)]),np.array([False,True]))==[.5]
    assert maximum(prepare(np.array([0.,1.]),[np.zeros(2)]),np.array([False,True]))==[1.]
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as z:
        end=z['t'].astype('int64');p=z['cut']-z['prior'];y=z['y'].astype(bool)
    assert len(end)==43800 and end.max()<1640995200 and np.all(np.diff(end)>0)
    t=end-3600
    Y=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    H=(t//3600)%24
    g=[np.zeros(len(t)),Y,H,Y*24+H]
    jobs=prepare(p,g)
    complete=[]
    for a in np.unique(Y):
        i=np.flatnonzero(Y==a)
        lo=np.datetime64(str(a),'s').astype(int);hi=np.datetime64(str(a+1),'s').astype(int)
        if np.array_equal(t[i],np.arange(lo,hi,3600)):complete.append(int(a))
    j=np.isin(Y,complete);gg=[x[j] for x in g];jj=prepare(p[j],gg);z=y[j]
    rng=np.random.default_rng(20261214)
    groups=[np.flatnonzero(Y[j]==a) for a in complete]
    null=[]
    for _ in range(128):
        m=z.copy()
        for i in groups:
            m[i]=np.roll(z[i],168*rng.integers(1,52))
        null.append(maximum(jj,m))
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    return dict(n=len(t),cut=float(w[(p>0)==y].sum()),groups=['global','year','hour','year_hour'],
                full_oracle=maximum(jobs,y),comparison_years=complete,n_comparison=len(z),
                matched_oracle=maximum(jj,z),null_quantiles=np.quantile(null,[.025,.5,.975],axis=0).tolist())
if __name__=='__main__':print(json.dumps(run('exotic54/private_predictions.npz'),indent=2))
