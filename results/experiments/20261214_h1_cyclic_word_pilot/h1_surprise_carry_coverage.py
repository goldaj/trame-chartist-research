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

from collections import deque
def replay(T,sym,reset):
    d=deque(maxlen=8)
    vote=[];counts=[];prev=None
    for t,row in zip(T,sym):
        if prev is None or t!=prev+1:d.clear()
        hit=0;n=0
        for a in map(int,row):
            if fire(tuple(d),a):
                n+=1
                if a!=1:hit=a-1
                if reset:d.clear();continue
            d.append(a)
        vote.append(hit);counts.append(n);prev=t
    return np.array(vote),np.array(counts)
def run(source,reference):
    T,P=load(Path(source),2021)
    Q=P[:,4::5]
    R=np.diff(Q,prepend=0,axis=1)
    sym=np.where(R>5,2,np.where(R<-5,0,1))
    vc,mc=replay(T,sym,False)
    vr,mr=replay(T,sym,True)
    n=200
    for reset,v,m in [(False,vc,mc),(True,vr,mr)]:
        a,b=replay(T[:n],sym[:n],reset)
        assert np.array_equal(a,v[:n]) and np.array_equal(b,m[:n])
        cut=np.flatnonzero(np.diff(T)>1)+1
        for j in cut:
            a,b=replay(T[j:j+1],sym[j:j+1],reset)
            assert a[0]==v[j] and b[0]==m[j]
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
    Y=y[i]; Q=p[i];ok=Q==Y
    ww=.5/np.bincount(y.astype(int))[y.astype(int)]
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    base=float(w@ok);gl=float(ww@(p==y))
    g=np.unique(Z//86400,return_inverse=True)[1]
    den=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(den.shape[1],size=(2048,den.shape[1]))
    def assess(m,v):
        pred=np.where(m&(v!=0),v>0,Q)
        d=(pred==Y).astype(int)-ok.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return dict(n=int(m.sum()),mask_errors=int((m&~ok).sum()),
            oracle=gl+float(ww[i]@(m&~ok)),ba=base+float(w@d),gl=gl+float(ww[i]@d),
            repairs=int((d>0).sum()),harms=int((d<0).sum()),
            ci=np.quantile(.5*(sums[:,boot].sum(axis=-1)/den[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist())
    a=vc[j]!=0;b=vr[j]!=0
    return dict(n=len(i),local_cut=base,global_cut=gl,carry_tokens=int(mc[j].sum()),reset_tokens=int(mr[j].sum()),
          shared=int((a&b).sum()),disagree_on_shared=int((a&b&(vc[j]!=vr[j])).sum()),
          carry_only=int((a&~b).sum()),reset_only=int((b&~a).sum()),
          carry_only_errors=int((a&~b&~ok).sum()),reset_only_errors=int((b&~a&~ok).sum()),
          union_oracle=gl+float(ww[i]@((a|b)&~ok)),
          carry=assess(a,vc[j]),reset=assess(b,vr[j]),carry_net=assess(a,np.sign(P[j,-1])),reset_net=assess(b,np.sign(P[j,-1])),
          carry_repairs_exclusive=int(((vc[j]!=0)&((vc[j]>0)==Y)&~ok&((vr[j]==0)|((vr[j]>0)!=Y))).sum()),
          reset_repairs_exclusive=int(((vr[j]!=0)&((vr[j]>0)==Y)&~ok&((vc[j]==0)|((vc[j]>0)!=Y))).sum()))

if __name__=='__main__':
    print(json.dumps(run(*sys.argv[1:]),indent=2,allow_nan=False))
