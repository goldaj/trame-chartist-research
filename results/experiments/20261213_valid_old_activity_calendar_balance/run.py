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
                v.append(float(row[5]))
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
mt,mp,mv=records([DATA/n for n in sorted(M)],60)
j,k,has=cohort(ts,price,vol)
keep=has&(ts[j]+2*H1<END)
j,k=j[keep],k[keep]
t=ts[j]+2*H1
y=price[k]>price[j]
assert np.all(ts[k]+H1==t) and t.max()<END
P=Path('tmp-h1-cut-pre2017/a.npz')
hh=sha256()
with np.load(P) as z:
    for key in ('t','y','prior','cut'):
        hh.update(key.encode());hh.update(z[key].tobytes())
    assert hh.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    at,ay,prior,cp=(z[key] for key in ('t','y','prior','cut'))
ix=np.searchsorted(t,at)
assert len(at)==25391 and np.array_equal(t[ix],at) and np.array_equal(ay,y[ix])
assert np.isfinite(mv).all() and (mv>=0).all()
P=Path('exotic719/a/private_predictions.npz')
assert sha256(P.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(P) as z:
    jref=np.searchsorted(z['t_train'],at)
    assert np.array_equal(z['t_train'][jref],at) and np.array_equal(z['y_train'][jref],ay)
    rp,rt=z['ranks'][jref],z['prior_train'][jref]
u=at[:,None]-np.array([120,61])[None,:]*60
g=np.searchsorted(mt,u)
assert np.all(mt[g]==u) and np.all(g[:,1]-g[:,0]==59)
pref=np.r_[0,np.cumsum(mv>0)]
active=pref[g[:,1]+1]-pref[g[:,0]]
assert np.all((active>=0)&(active<=60))
flat=price[j[ix]]==price[k[ix]]
assert not ay[flat].any()
def metrics(p,t,m):
    su=ay&m;sd=~ay&m
    d=p>t
    if not (su.any() and sd.any()):return None
    return dict(ba=float((d[su].mean()+(~d[sd]).mean())/2),brier=float(np.mean((p[m]-ay[m])**2)))
yrs=at.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
for yr in (2014,2015,2016):
    assert np.any(yrs==yr)
masks=[(active>=31)&(active<=50),(active>=51)&(active<=60)]
o=at-H1
wd=(o//86400+3)%7
slot=o//14400%6
yr=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
levels=np.unique(np.c_[yr,wd,slot],axis=0)
classes=[~ay,ay]
state=[(cp>prior)==ay,(rp>rt)==ay]
def cal(usable):
    n=np.zeros(2,dtype=int);cells=np.zeros(2,dtype=int)
    same=np.zeros((2,2),dtype=int)
    score=np.zeros((2,2,2))
    for k,j,l in levels:
        common=(yr==k)&(wd==j)&(slot==l)&usable
        for c,cl in enumerate(classes):
            mask=[m&common&cl for m in masks]
            ns=[int(m.sum()) for m in mask]
            w=min(ns)
            if w<5:continue
            n[c]+=w;cells[c]+=1
            same[:,c]+=ns
            for z,t in enumerate(state):
                for i,m in enumerate(mask):score[z,i,c]+=w*t[m].mean()
    assert np.all(n)
    return dict(cells=cells.tolist(),balanced_weights=n.tolist(),eligible=same.tolist(),scores=(score/n).mean(2).tolist())
print(json.dumps(dict(raw=[[metrics(cp,prior,m),metrics(rp,rt,m)] for m in masks],all=cal(np.ones(len(ay),bool)),no_flat=cal(~flat)),sort_keys=True))
