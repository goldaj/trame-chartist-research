from valid_two_barrier_reentry_market import SH
from gram_typed_neutral_stutter import emit
import hashlib,datetime as dt,csv,gzip,numpy as np,json
from pathlib import Path
from collections import Counter
def typed_features(yr):
    f=Path(f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==SH[yr]
    lo=dt.datetime(yr,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(yr+1,1,1,tzinfo=dt.timezone.utc)-lo).days*1440
    M=np.full((n,3),np.nan)
    with gzip.open(f,'rt') as h:
        for x in csv.DictReader(h):
            t=dt.datetime.fromisoformat(x['datetime_utc'])
            assert t.year==yr and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-lo).total_seconds())//60
            if i==n-1:continue
            assert np.isnan(M[i,0]);M[i]=[float(x[k]) for k in ('open','close','volume')]
    A=M.reshape(-1,60,3)
    good=np.isfinite(A).all(axis=(1,2));A=A[good]
    T=int(lo.timestamp())+(2+np.flatnonzero(good))*3600
    R=np.diff(A[:,:,1],prepend=A[:,0,0,None],axis=1)
    S=np.where(A[:,:,2]==0,'I',np.where(R>0,'U',np.where(R<0,'D','F')))
    out=[]
    for x in S:
        a=emit(x);b=emit(x,True)
        out.append((a[0][-1] if a else 0,b[0][-1] if b else 0))
    return T,np.array(out)

def run():
    T,F=typed_features(2021)
    f=Path('exotic54/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as D:
        t=D['t'].astype('int64')-3600;p=D['cut']>D['prior'];y=D['y'].astype(bool)
    Z,i,j=np.intersect1d(t,T,return_indices=True);signal=F[j]
    assert Z.max()+3600<1640995200 and len(t)==43800
    Y=y[i];Q=p[i];ok=Q==Y;n=len(Y);a,b=signal.T
    both=(a!=0)&(b!=0);union=(a!=0)|(b!=0)
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
    wg=.5/np.bincount(y.astype(int))[y.astype(int)]
    base=float(w[ok].sum());gl=float(wg[p==y].sum())
    g=np.unique(Z//86400,return_inverse=True)[1]
    W=np.stack([np.bincount(g,weights=(Y==s)) for s in (False,True)])
    boot=np.random.default_rng(20261214).integers(W.shape[1],size=(2048,W.shape[1]))
    def compare(x,y0):
        d=x.astype(int)-y0.astype(int)
        sums=np.stack([np.bincount(g,weights=d*(Y==s)) for s in (False,True)])
        return np.quantile(.5*(sums[:,boot].sum(axis=-1)/W[:,boot].sum(axis=-1)).sum(axis=0),[.025,.975]).tolist()
    out=dict(n=n,cut=base,global_cut=gl,typed=int((a!=0).sum()),naive=int((b!=0).sum()),
             shared=int(both.sum()),union_count=int(union.sum()),global_oracle=gl+float(wg[i][union&~ok].sum()))
    preds={}
    for name,v,mask in [('typed_native',a,a!=0),('naive_native',b,b!=0),('typed_common',a,both),
                        ('naive_common',b,both),('naive_only',b,(b!=0)&(a==0)),('typed_only',a,(a!=0)&(b==0))]:
        hit=np.where(mask,v>0,Q)==Y;preds[name]=hit
        d=hit.astype(int)-ok.astype(int)
        out[name]=dict(local=base+float(w@d),gl=gl+float(wg[i]@d),repairs=int((d>0).sum()),harms=int((d<0).sum()),
                       ci_vs_cut=compare(hit,ok))
    out['typed_minus_naive_common_ci']=compare(preds['typed_common'],preds['naive_common'])
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
