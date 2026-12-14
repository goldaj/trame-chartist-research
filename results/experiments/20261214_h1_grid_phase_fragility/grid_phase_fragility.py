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
def phase_votes(z):
    assert z.ndim==2 and z.shape[1]==12 and np.isfinite(z).all()
    phase=np.array([0.,.25,.5,.75])
    levels=np.floor(z[:,:,None]/25.+phase)
    steps=np.sign(np.diff(levels,axis=1,prepend=0))
    V=np.zeros((len(z),len(phase)))
    for k in range(12):
        V=np.where(steps[:,k]!=0,steps[:,k],V)
    return V

def fixture():
    X=np.stack([np.zeros(12),np.linspace(10,100,12),np.linspace(-10,-100,12)])
    assert np.array_equal(phase_votes(X),np.array([[0,0,0,0],[1,1,1,1],[-1,-1,-1,-1]]))
    p=np.array([[30.,18.]+[18.]*10])
    got=phase_votes(p)
    assert (got>0).any() and (got<0).any()

def run(source,reference):
    fixture()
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
    assert np.all(Z-(T[j]+1)*3600==3600) and np.all(Z+3600<1640995200)
    S=P[j,4::5]
    V=phase_votes(S)
    mask=(V<0).any(1)&(V>0).any(1)
    amp=np.abs(np.diff(S,prepend=0,axis=1)).sum(1)
    Y=y[i]; Q=p[i];ok=Q==Y
    ww=.5/np.bincount(y.astype(int))[y.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    base=float(w@ok);gl=float(ww@(p==y))
    mo=Z.astype('datetime64[s]').astype('datetime64[M]').astype(int)
    ampband=np.digitize(amp,(100,300,1000))
    _,clusters=np.unique(np.column_stack([mo,Z//3600%24,ampband]),axis=0,return_inverse=True)
    I=[np.flatnonzero(clusters==r) for r in np.unique(clusters)]
    gen=np.random.default_rng(20261214)
    neg=[]
    for _ in range(64):
        v=np.zeros(len(Z),bool)
        for ii in I:
            v[ii]=gen.permutation(mask[ii])
        assert v.sum()==mask.sum()
        neg.append(int((v&~ok).sum()))
    d=(np.where(mask,~Q,Q)==Y).astype(int)-ok.astype(int)
    g=np.unique(Z//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
    return dict(n=len(i),mask=int(mask.sum()),local_cut=base,global_cut=gl,local_errors=int((~ok).sum()),
                repairs=int((d>0).sum()),harms=int((d<0).sum()),
                errors_in_perm_mask=np.quantile(neg,[.025,.5,.975]).tolist(),
                oracle_global=gl+float(ww[i]@(mask&~ok)),actual_global=gl+float(ww[i]@d),
                actual_local=base+float(w@d),
                delta_ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())

if __name__=='__main__':
    print(json.dumps(run(*sys.argv[1:]),indent=2,allow_nan=False))
