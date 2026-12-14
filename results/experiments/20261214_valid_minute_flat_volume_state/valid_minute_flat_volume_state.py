from valid_two_barrier_reentry_market import SH
from pathlib import Path
import datetime as dt,csv,gzip,hashlib,numpy as np,json
def run(f,yr):
    assert hashlib.sha256(f.read_bytes()).hexdigest()==SH[yr]
    lo=dt.datetime(yr,1,1,tzinfo=dt.timezone.utc)
    hi=dt.datetime(yr+1,1,1,tzinfo=dt.timezone.utc)
    K=(hi-lo).days*1440
    M=np.full((K,5),np.nan)
    with gzip.open(f,'rt') as h:
        for a in csv.DictReader(h):
            t=dt.datetime.fromisoformat(a['datetime_utc'])
            assert t.year==yr and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-lo).total_seconds())//60
            if i==K-1:continue
            assert np.isnan(M[i,0]);M[i]=[float(a[k]) for k in ('open','high','low','close','volume')]
    ex=np.isfinite(M).all(axis=1);exists=ex[:-1]
    assert (M[ex,4]>=0).all() and (M[ex,:4]>0).all()
    x=M[:-1];flat=exists&(x[:,1]==x[:,2]);z=exists&(x[:,4]==0)
    traded=flat&~z
    adjacent=exists[1:]&exists[:-1];same=(x[1:,3]==x[:-1,3])&adjacent
    def hrs(m):return np.r_[m,False].reshape(-1,60).any(axis=1)[:-1]
    complete=~hrs(~exists)
    out=dict(eligible_utc_minutes=K-1,recorded=int(exists.sum()),absent=int((~exists).sum()),
             recorded_zero_volume=int(z.sum()),flat_zero=int((flat&z).sum()),flat_positive_volume=int(traded.sum()),
             nonflat_zero=int((~flat&z).sum()),adjacent_flat_close_positive=int((same&~z[1:]).sum()),
             adjacent_zero_volume_changed_close=int((adjacent&~same&z[1:]).sum()),
             complete_hours=int(complete.sum()),hours_with_absent=int(hrs(~exists).sum()),
             complete_hours_with_zero_volume=int((complete&hrs(z)).sum()),
             complete_hours_flat_but_positive_volume=int((complete&hrs(traded)).sum()),
             complete_hours_both_states=int((complete&hrs(z&flat)&hrs(traded)).sum()))
    return out
if __name__=='__main__':
    print(json.dumps({yr:run(Path(f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz'),yr) for yr in (2016,2021)},indent=2))
