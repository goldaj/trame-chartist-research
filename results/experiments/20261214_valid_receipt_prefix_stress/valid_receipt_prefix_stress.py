from valid_two_barrier_reentry_market import SH
from gram_typed_neutral_stutter import emit
import hashlib,datetime as dt,csv,gzip,numpy as np,json
from pathlib import Path
from collections import Counter
def run(yr):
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
    A=M.reshape(-1,60,3);A=A[np.isfinite(A).all(axis=(1,2))]
    R=np.diff(A[:,:,1],prepend=A[:,0,0,None],axis=1)
    S=np.where(A[:,:,2]==0,'I',np.where(R>0,'U',np.where(R<0,'D','F')))
    rng=np.random.default_rng(20261214)
    out=Counter(n=len(S))
    delay=rng.integers(0,3,size=(len(S),60))
    for w,d in zip(S,delay):
        receipt=np.arange(1,61)+d
        ref=emit(w)
        if not ref:continue
        a,_,border,sign=ref[0]
        M=border+1
        L=int(receipt[border])
        available=int(receipt[:M].max())
        prefix=next((k for k in range(60) if receipt[k]>55),60)
        live=emit(w[:prefix])
        assert bool(live)==(available<=55) and (not live or live[0]==ref[0])
        assert M<=L<=available<=M+2
        out['market_cutoff']+=M<=55
        out['last_receipt_cutoff']+=L<=55
        out['prefix_receipt_cutoff']+=available<=55
        out['conservative_cutoff']+=M<=53
        out['market_too_early']+=M<=55<available
        out['last_receipt_too_early']+=L<=55<available
        out['conservative_lost']+=M>53 and available<=55
        out['ever_late_after_last']+=L<available
    return out
if __name__=='__main__':print(json.dumps(run(2021),indent=2))
