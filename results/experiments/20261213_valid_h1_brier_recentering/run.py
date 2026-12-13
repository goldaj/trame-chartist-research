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

from research.token_grammar.oofseed_h1 import estimate
Z=np.column_stack([np.sign(prices[jj-1,None]-prices[jj[:,None]-np.arange(2,n+2)]).mean(1)/2 for n in (1,4,8,15)])
yy=label>0
pa=Path('tmp-h1-cut-pre2017/a.npz');pb=Path('exotic719/a/private_predictions.npz')
assert sha256(pb.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(pa) as z:
    hw=sha256()
    for k in ('t','y','prior','cut'):
        hw.update(k.encode());hw.update(z[k].tobytes())
    assert hw.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    A,P,R,Y=(z[k] for k in ('t','prior','cut','y'))
with np.load(pb) as z:
    _,u,v=np.intersect1d(A,z['t_train'],return_indices=True)
    assert np.array_equal(u,np.arange(len(A))) and np.array_equal(Y,z['y_train'][v])
    Q=z['prior_train'][v];r=z['ranks'][v]
j=np.searchsorted(tt,A)
assert np.array_equal(tt[j],A) and np.array_equal(yy[j],Y)
m=month(A)
align=[];native=[]
for d in np.unique(m):
    first=int(d.astype('datetime64[s]').astype(int))
    c=tt<first-20*H1
    ev=np.isin(tt,A[m==d])
    assert np.array_equal(tt[ev],A[m==d])
    assert np.all(P[m==d]==yy[c&shared].mean()) and np.all(Q[m==d]==yy[c].mean())
    native.append(estimate(Z,yy,c,ev))
    align.append(estimate(Z,yy,c&shared,ev))
a=np.concatenate(align)
assert np.array_equal(np.concatenate(native),r)
p={'cut':R,'native':r,'aligned':a}
D={k:z>(Q if k=='native' else P) for k,z in p.items()}

recent=r-Q+P
z=np.clip(recent,0,1)
a0=(r-Y)**2-(z-Y)**2
a1=(z-Y)**2-(a-Y)**2
val=(r-Y)**2-(a-Y)**2
assert np.max(np.abs(a0+a1-val))<1e-14
m=D['native']!=D['aligned']
assert int(m.sum())==278
d=(a> P).astype(int)
out={}
for n,k in [('same',~m),('changed',m)]:
    out[n]=dict(n=int(k.sum()),gain=float(np.sum(val[k])/len(Y)),center=float(np.sum(a0[k])/len(Y)),refit=float(np.sum(a1[k])/len(Y)))
print(json.dumps(dict(n=len(Y),clipped=int(np.sum(z!=recent)),old=float(np.mean((r-Y)**2)),new=float(np.mean((a-Y)**2)),
    center=float(np.mean((z-Y)**2)),center_gain=float(a0.mean()),refit_gain=float(a1.mean()),total=float(val.mean()),
    subsets=out),sort_keys=True))
