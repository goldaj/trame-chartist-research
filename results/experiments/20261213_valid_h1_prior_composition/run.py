import csv,gzip
from datetime import datetime
import traceback
from hashlib import sha1,sha256
import json,sys
from pathlib import Path
import numpy as np
from research.s3r_exotic import cut
from research.s3r_exotic.dr8 import H1,SOURCE,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock
from research.s3r_exotic.pivot import describe as pivot
from research.s3r_exotic.cushion import describe as cushion
DATA=Path('input')
END=int(np.datetime64('2017','s').astype(int))
# Source manifest Git blob eefb774ac797ba4bf37eb258ccdaa8108d113973.
M={"BTCUSD_bitstamp_1min_2012.csv.gz":[1542568,"39ade7cebcf9e1f0455e8598cc24111d70533cd7"],"BTCUSD_bitstamp_1min_2013.csv.gz":[4534716,"702a919a687efa81d022a5dc263598568f613262"],"BTCUSD_bitstamp_1min_2014.csv.gz":[5876556,"1543afbd3038f76fea6a4f56a39d3e74d7268943"],"BTCUSD_bitstamp_1min_2015.csv.gz":[5604297,"bac49cf7a111520c729f325e0cd2f57233032ecc"],"BTCUSD_bitstamp_1min_2016.csv.gz":[5151558,"834ec1fc110bc037009a506b4b717de5326cdb89"]}
def records(paths,step):
    t=[]; p=[]; v=[]
    for path in paths:
        with gzip.open(path,'rt',encoding='utf-8',newline='') as f:
            r=csv.reader(f)
            assert next(r)[:6]==['datetime_utc','open','high','low','close','volume']
            for row in r:
                dt=int(datetime.fromisoformat(row[0]).timestamp())
                if dt>=END:break
                assert row[0].endswith('+00:00') and dt%step==0 and (not t or t[-1]<dt)
                t.append(dt);p.append(float(row[4]))
                if step==H1:v.append(float(row[5]))
    vals=np.asarray(p)
    assert np.isfinite(vals).all() and (vals>0).all()
    return np.asarray(t),vals,np.asarray(v)

src=DATA/'BTCUSD_bitstamp_hourly_2012-2026.csv.gz'
assert sha256(src.read_bytes()).hexdigest()==SOURCE
ts,prices,vol=records([src],H1)
j,k,has=cohort(ts,prices,vol)
ct=ts[j]+2*H1
ct=ct[has&(ct<END)]
all_t=ts+H1
jj=np.arange(16,len(ts))
jj=jj[(ts[jj]-ts[jj-16]==16*H1)&(all_t[jj]<END)]
tt=all_t[jj]
label=np.sign(prices[jj]-prices[jj-1])
shared=np.isin(tt,ct)
assert shared.sum()==len(ct) and np.array_equal(tt[shared],ct)
with np.load('tmp-h1-cut-pre2017/a.npz') as z:
    A=z['t'];P=z['prior']
with np.load('exotic719/a/private_predictions.npz') as z:
    B=z['t_train'];Q=z['prior_train']
m=month(A)
def summary(mask):
    return [int(np.sum(mask&(label==x))) for x in (-1,0,1)]
out=[]
for d in np.unique(m):
    first=int(d.astype('datetime64[s]').astype(int))
    c=tt<first-20*H1
    same=c&shared
    excl=c&~shared
    one=np.mean(label[same]>0); two=np.mean(label[c]>0)
    assert np.all(P[m==d]==one) and np.all(Q[month(B)==d]==two)
    factor=excl.sum()/c.sum()
    lift=one-np.mean(label[excl]>0)
    assert abs(one-two-factor*lift)<1e-14
    out.append(dict(month=str(d),common=summary(same),excluded=summary(excl),
        excluded_fraction=factor,stable_excluded=np.mean(label[excl]==0),gap_p=one-two,common_p=one,broad_p=two))
span=lambda k:[float(min(x[k] for x in out)),float(max(x[k] for x in out))]
print(json.dumps(dict(months=len(out),latest=out[-1],range={k:span(k) for k in ('excluded_fraction','stable_excluded','gap_p')}),sort_keys=True))
