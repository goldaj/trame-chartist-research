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
    out=Counter(n=len(S))
    for x in S:
        a=emit(x);b=emit(x,True)
        out['typed']+=bool(a);out['naive']+=bool(b)
        if a:out['typed_wall_gt5']+=a[0][2]-a[0][1]+1>5
        if a and not b:out['typed_only']+=1
        if b and not a:out['naive_only']+=1
        if a and b:
            out['both']+=1;out['clock_diff']+=a[0][2]!=b[0][2];out['sense_diff']+=a[0][3]!=b[0][3]
    return out
if __name__=='__main__':print(json.dumps({yr:run(yr) for yr in (2016,2021)},indent=2))
