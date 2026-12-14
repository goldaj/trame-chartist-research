from valid_two_barrier_reentry_market import SH
from pathlib import Path
import numpy as np,csv,gzip,datetime as dt,json,hashlib
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def read(f,year):
    assert hashlib.sha256(f.read_bytes()).hexdigest()==SH[year]
    start=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    end=dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)
    M=np.full(((end-start).days*1440,3),np.nan)
    with gzip.open(f,'rt') as h:
        for row in csv.DictReader(h):
            t=dt.datetime.fromisoformat(row['datetime_utc'])
            assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-start).total_seconds())//60
            if i==len(M)-1:continue
            assert np.isnan(M[i,0]);M[i]=[float(row[k]) for k in ('open','close','volume')]
    M=M.reshape(-1,60,3)
    out=[];Y=[];T=[]
    raw=0;skips=0
    def desc(a,rank=False):
        s=np.sign(a)
        if rank:
            _,i,n=np.unique(np.abs(a),return_inverse=True,return_counts=True)
            r=np.cumsum(n)-(n-1)/2
            momentum=float(r[i]@s/r[i].sum())
        else:momentum=float(a.sum())
        return [momentum,s.mean(),(a==0).mean()]
    for j in range(len(M)-2):
        X=M[j];labels=M[j+1:j+3,-1,1]
        if not (np.isfinite(X).all() and np.isfinite(labels).all()):continue
        raw+=1
        i=np.flatnonzero(X[:,2]>0)
        if len(i)<12:skips+=1;continue
        assert np.all(X[:,:2]>0)
        R=np.diff(np.log(X[:,1]),prepend=np.log(X[0,0]))*10000
        a=i[-12:];b=R[a[0]:]
        out.append([desc(v,rank) for rank in (False,True) for v in (R[-12:],R[a],b)])
        T.append(int(start.timestamp())+(j+2)*3600)
        Y.append(labels[1]>labels[0])
    return np.array(T),np.array(Y,dtype=bool),np.array(out),dict(origins=raw,skips=skips,common=len(Y))
def run():
    A,B=[read(Path(f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz'),yr) for yr in (2016,2021)]
    f=Path('exotic54/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as d:
        o=d['t'].astype('int64')-3600;p=d['cut'];q=d['prior'];y=d['y'].astype(bool)
    Z,i,j=np.intersect1d(B[0],o,return_indices=True)
    assert np.array_equal(B[1][i],y[j]) and Z.max()+3600<1640995200
    labels=y[j]
    g=np.unique(Z//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(labels==c)) for c in (False,True)])
    t=np.random.default_rng(20261214).integers(den.shape[1],size=(1024,den.shape[1]))
    def ba(hit):return float(np.mean([hit[labels==c].mean() for c in (False,True)]))
    cb=(p[j]>q[j])==labels
    out=dict(train=A[3],monitor=B[3],paired=len(Z),cut=ba(cb),cut_brier=float(np.mean((p[j]-labels)**2)))
    baselines={}
    def delta(hit,other):
        d=hit.astype(int)-other.astype(int)
        s=np.stack([np.bincount(g,weights=d*(labels==c)) for c in (False,True)])
        boot=.5*(s[:,t].sum(axis=-1)/den[:,t].sum(axis=-1)).sum(axis=0)
        return np.quantile(boot,[.025,.975]).tolist()
    for k,name in enumerate(('utc','active','duration','rank_utc','rank_active','rank_duration')):
        R=make_pipeline(StandardScaler(),LogisticRegression(C=1.,class_weight='balanced',max_iter=1000))
        R.fit(A[2][:,k],A[1]);pr=R.predict_proba(B[2][i,k])[:,1];hit=(pr>.5)==labels
        key=name.removeprefix('rank_')
        if k<3:baselines[key]=hit
        out[name]=dict(ba=ba(hit),brier=float(np.mean((pr-labels)**2)),
                       vs_cut=delta(hit,cb),vs_unranked=delta(hit,baselines[key]),
                       decisions_changed_vs_unranked=int((hit!=baselines[key]).sum()))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
