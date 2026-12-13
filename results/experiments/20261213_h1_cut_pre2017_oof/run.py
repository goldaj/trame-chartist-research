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
cut.check()
src=DATA/'BTCUSD_bitstamp_hourly_2012-2026.csv.gz'
assert sha256(src.read_bytes()).hexdigest()==SOURCE
assert len(M)==5
for s,(n,h) in M.items():
    data=(DATA/s).read_bytes()
    assert len(data)==n and sha1(f'blob {n}\0'.encode()+data).hexdigest()==h
ts,price,vol=records([src],H1)
mt,mp,_=records([DATA/n for n in sorted(M)],60)
j,k,has=cohort(ts,price,vol)
keep=has&(ts[j]+2*H1<END)
j,k=j[keep],k[keep]
t=ts[j]+2*H1
y=price[k]>price[j]
assert np.all(ts[k]+H1==t) and t.max()<END
x=1e4*np.diff(np.log(price[j[:,None]+np.arange(-20,1)]),axis=1)
hour=np.c_[fields(x,4),clock(t-H1)[:,:4]]
pv,usable=pivot(ts[j],price[j],mt,mp)
f,mask=cushion(ts[j],price[j],mt,mp)
assert np.array_equal(mask,usable)
b=f['cushion']
block=np.c_[b[:,:15].reshape(len(t),3,5)[:,:,:3].reshape(len(t),9),b[:,-1:]]
F=np.c_[hour,pv['whole'],block]
q=np.zeros(len(t),bool); q[:8760]=True
mr=cut.align(ts[j],mt,mp)
assert np.array_equal(cut.suffix(t,b,mr,q,~q)[0]['cut'],block)
sel=[]; nfits=[]; preds=[]; priors=[]; gaps=[]; folds=[]
m=month(t)
for a in np.unique(m):
    start=int(a.astype('datetime64[s]').astype(int))
    tr=t<start-20*H1; ev=m==a
    if tr.sum()<8760:continue
    gaps.append(int((t[ev].min()-t[tr].max())//H1))
    assert gaps[-1]>20
    folds.append(str(a));nfits.append(int(tr.sum()));sel.append(np.flatnonzero(ev))
    priors.append(np.full(ev.sum(),y[tr].mean()))
    preds.append(ridge(F[tr],F[ev],y[tr]))
ix=np.concatenate(sel)
a,b,c=t[ix],y[ix],np.concatenate(priors)
p=np.concatenate(preds)
oof=Path('exotic719/a/private_predictions.npz')
assert sha256(oof.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(oof) as z:
    common,u,v=np.intersect1d(a,z['t_train'],return_indices=True)
    assert np.array_equal(b[u],z['y_train'][v])
    threshold_match=int(np.sum(c[u]==z['prior_train'][v]))
proof=dict(t=a,y=b,prior=c,cut=p)
hh=sha256()
for key,val in proof.items():
    hh.update(key.encode());hh.update(val.tobytes())
np.savez_compressed(sys.argv[1],**proof)
print(json.dumps(dict(n=len(a),first=folds[0],last=folds[-1],folds=len(folds),fit_min=min(nfits),
    gap_min=min(gaps),minute_usable=int(mask[ix].sum()),common_oofseed=len(common),threshold_exact=threshold_match,
    ba=100*float(ba(confusion(b,p,c).sum(0))),brier=float(np.mean((p-b)**2)),content_sha256=hh.hexdigest()),sort_keys=True))
