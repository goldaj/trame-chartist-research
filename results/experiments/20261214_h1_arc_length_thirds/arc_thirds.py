from pathlib import Path
import numpy as np
from collections import Counter
import sys,hashlib,gzip,json,csv,datetime as dt
SH={2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def load(p,year):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==SH[year]
    epoch=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-epoch).days
    A=np.full((n*1440,2),np.nan)
    with gzip.open(p,'rt') as f:
        for x in csv.DictReader(f):
            t=dt.datetime.fromisoformat(x['datetime_utc']);assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-epoch).total_seconds())//60
            if i==len(A)-1:continue
            assert np.isnan(A[i,0]);A[i]=float(x['open']),float(x['close'])
    A=A.reshape(-1,60,2);good=np.isfinite(A).all(axis=(1,2))
    t=np.flatnonzero(good)+(int(epoch.timestamp())//3600)
    B=A[good];assert np.all(B>0)
    return t,np.log(B[:,:,1]/B[:,0,0,None])*1e4
def words(P):
    assert P.ndim==2 and P.shape[1]==60 and np.isfinite(P).all()
    arc=np.abs(np.diff(P,prepend=0,axis=1)).cumsum(axis=1)
    first=(arc>=arc[:,-1:]/3).argmax(axis=1)
    second=(arc>=2*arc[:,-1:]/3).argmax(axis=1)
    j=np.arange(len(P))
    return np.sign(np.column_stack((P[j,first],P[j,second]-P[j,first],P[:,-1]-P[j,second])))

def fixtures():
    regular=np.arange(1,61,dtype=float)
    test=np.r_[np.arange(1,21),np.arange(19,-1,-1),np.arange(1,21.)].reshape(1,-1)
    assert np.array_equal(words(regular[None]),[[1,1,1]])
    assert np.array_equal(words(test),[[1,-1,1]])
    assert np.array_equal(words(test),words(8*test))
    assert np.array_equal(words(np.zeros((1,60))),[[0,0,0]])
    for length in (59,61):
        try: words(np.zeros((1,length)))
        except AssertionError: pass
        else: raise AssertionError("incorrect window length")

def run(source,reference):
    fixtures()
    T,P=load(Path(source),2021)
    f=Path(reference)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f,allow_pickle=False) as D:
        ts=D['t'].astype('int64')
        assert len(ts)==43800 and ts.max()<1640995200 and np.all(np.diff(ts)>0)
        t=ts-3600
        p=D['cut']>D['prior']
        y=D['y'].astype(bool)
    Z,i,j=np.intersect1d(t,(T+2)*3600,return_indices=True)
    assert (Z-(T[j]+1)*3600==3600).all() and (Z+3600<1640995200).all()
    P=P[j]
    a,b,c=words(P).T
    mask=(a*b<0)&(c!=0)
    Y=y[i]; Q=p[i];ok=Q==Y
    ww=.5/np.bincount(y.astype(int))[y.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    base=float(w[ok].sum());gl=float(ww[p==y].sum())
    g=np.unique(Z//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    out=dict(n=len(i),mask=int(mask.sum()),utc_days=den.shape[1],local_cut=base,global_cut=gl)
    for name,v in [('arc',c),('fixed_20min',np.sign(P[:,-1]-P[:,39])),('hour_net',np.sign(P[:,-1]))]:
        prediction=np.where(mask&(v!=0),v>0,Q)
        hit=prediction==Y;d=hit.astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        out[name]=dict(local=base+float(w@d),gl=gl+float(ww[i]@d),changes=int((prediction!=Q).sum()),repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    return out

if __name__=='__main__':
    print(json.dumps(run(*sys.argv[1:]),indent=2))
