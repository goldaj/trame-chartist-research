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
ALPHABET=range(3)
def stats(p):
    C=Counter(p)
    T=Counter(zip(p,p[1:]))
    prev=p[-1]
    ctx=sum(T[prev,k] for k in ALPHABET)
    return C,T,ctx

def fire(p,a):
    if not p:return False
    C,T,ctx=stats(p)
    return ctx>=3 and 2*(T[p[-1],a]+1)*(len(p)+3)<=(C[a]+1)*(ctx+3)

def emit(word):
    for i,a in enumerate(word):
        if fire(word[:i],a):return i+1
    return None

def fixture():
    a=(0,0,1,1,1,1,0); b=(0,1,0,1,1,1,0)
    assert emit(a)==7 and emit(b) is None
    assert emit(a+(1,0,2))==emit(a)
    assert emit(tuple((x+1)%3 for x in a))==emit(a)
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
    prices=P[j,14::5]
    R=np.diff(prices,axis=1)
    assert R.shape[1]==9
    sym=np.where(R>5,2,np.where(R<-5,0,1))
    first=np.array([emit(tuple(x)) or 0 for x in sym])
    mask=first>0
    z=np.where(mask,sym[np.arange(len(i)),np.maximum(first-1,0)]-1,0)
    Y=y[i]; Q=p[i];ok=Q==Y
    ww=.5/np.bincount(y.astype(int))[y.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    base=float(w@ok);gl=float(ww@(p==y))
    g=np.unique(Z//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    out=dict(n=len(i),mask=int(mask.sum()),directional=int((z!=0).sum()),
             first_counts=np.bincount(first,minlength=10)[1:].tolist(),cut=base,global_cut=gl,
             mask_errors=int((mask&~ok).sum()),oracle=gl+float(ww[i]@(mask&~ok)),
             directional_errors=int(((z!=0)&~ok).sum()),directional_oracle=gl+float(ww[i]@((z!=0)&~ok)))
    for n,v in [('clause',z),('last_m5',np.sign(R[:,-1])),('net_45m',np.sign(R.sum(1)))]:
        pred=np.where(mask&(v!=0),v>0,Q)
        d=(pred==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        out[n]=dict(ba=base+float(w@d),gl=gl+float(ww[i]@d),repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    return out

if __name__=='__main__':
    print(json.dumps(run(*sys.argv[1:]),indent=2,allow_nan=False))
