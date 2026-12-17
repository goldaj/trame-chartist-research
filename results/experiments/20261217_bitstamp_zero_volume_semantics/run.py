"""Audit closed-minute zero-volume semantics, without fitting or altering labels."""
import json,sys
from pathlib import Path
import numpy as np,pandas as pd
root=Path(sys.argv[1])
out={}
for yr in (2019,2020,2021):
 a=pd.read_csv(root/f"BTCUSD_bitstamp_1min_{yr}.csv.gz")
 t=pd.to_datetime(a.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
 assert np.all(np.diff(t)>0)
 assert np.datetime64(f"{yr}-01-01","s").astype(int)<=t[0]<=t[-1]<np.datetime64(f"{yr+1}-01-01","s").astype(int)
 p=a[['open','high','low','close']].to_numpy()
 assert np.isfinite(p).all() and (p>0).all() and (a.volume>=0).all()
 zero=a.volume.to_numpy()==0
 flat=np.all(p==p[:,[0]],axis=1)
 prev=np.r_[False,(np.diff(t)==60)&(p[1:,3]==p[:-1,3])]
 prev_known=np.r_[False,np.diff(t)==60]
 h=t//3600
 _,ix=np.unique(h,return_inverse=True)
 hz=np.bincount(ix,weights=zero)
 hn=np.bincount(ix)
 last5=(t%3600)>=3300
 out[yr]=dict(minutes=len(t),gaps=int(np.sum(np.diff(t)!=60)),zero=int(zero.sum()),
    zero_nonflat=int((zero&~flat).sum()),zero_close_not_prev=int((zero&prev_known&~prev).sum()),
    positive_flat=int((~zero&flat).sum()),zero_last5=int((zero&last5).sum()),
    affected_h=int((hz>0).sum()),allzero_h=int(((hz==60)&(hn==60)).sum()),
    complete_h=int((hn==60).sum()))
print(json.dumps(out,indent=2))
