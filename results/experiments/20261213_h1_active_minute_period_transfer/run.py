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
END=int(np.datetime64('2022','s').astype(int))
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
manifest=json.loads(Path('input-manifest.json').read_text())
m={}
for f in manifest['files']:
    if f.get('interval_seconds')==60 and 2014<=f.get('year',0)<=2021:
        s=Path(f['relative_path']).name
        m[s]=(f['size_bytes'],f['git_blob_sha1'])
assert len(m)==8
for s,(n,h) in m.items():
    data=(DATA/s).read_bytes()
    assert len(data)==n and sha1(f'blob {n}\0'.encode()+data).hexdigest()==h
mt,mp,vol=records([DATA/n for n in sorted(m)],60)
src=DATA/'BTCUSD_bitstamp_hourly_2012-2026.csv.gz'
assert sha256(src.read_bytes()).hexdigest()==SOURCE
tt,pp,_=records([src],H1)
P=Path('tmp-h1-cut-pre2017/a.npz')
hh=sha256()
with np.load(P) as z:
    for key in ('t','y','prior','cut'):
        hh.update(key.encode());hh.update(z[key].tobytes())
    assert hh.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    old=[z[k] for k in ('t','y','prior','cut')]
p=Path('exotic54/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(p) as z:
    new=[z[k] for k in ('t','y','prior','cut')]
assert (len(old[0]),len(new[0]))==(25391,43800) and max(old[0])<min(new[0]) and max(new[0])<END
def calc(period):
    t,y,p,q=period;y=y.astype(bool)
    z=t[:,None]-np.array([2,1])[None,:]*3600
    j=np.searchsorted(tt,z)
    assert np.all(tt[j]==z) and np.array_equal(pp[j[:,1]]>pp[j[:,0]],y)
    x=t[:,None]-np.array([120,61])[None,:]*60
    g=np.searchsorted(mt,x); assert np.all(g<len(mt))
    good=(mt[g]==x).all(1)&(g[:,1]-g[:,0]==59)
    pf=np.r_[0,np.cumsum(vol>0)]
    count=pf[g[:,1]+1]-pf[g[:,0]]
    hit=(q>p)==y
    out=[]
    for a,b in [(0,10),(11,30),(31,50),(51,60)]:
        m=good&(count>=a)&(count<=b)
        N=[int((m&(y==k)).sum()) for k in [0,1]]
        H=[int((hit&m&(y==k)).sum()) for k in [0,1]]
        out.append(dict(n=N,hits=H,ba=(sum(h/n for h,n in zip(H,N))/2 if all(N) else None)))
    assert sum(sum(p['n']) for p in out)==good.sum()
    return dict(n=len(t),ok=int(good.sum()),strata=out)
a,b=calc(old),calc(new)
num=np.zeros((2,2));den=np.zeros(2,dtype=int);pool=[]
for z,j in zip(a['strata'],b['strata']):
    numpair=[]
    for k in [0,1]:
        w=min(z['n'][k],j['n'][k]);w=w if w>=20 else 0
        den[k]+=w;numpair.append(w)
        if w:
            num[0,k]+=w*z['hits'][k]/z['n'][k]
            num[1,k]+=w*j['hits'][k]/j['n'][k]
    pool.append(numpair)
print(json.dumps(dict(old=a,historical=b,common_class_counts=den.tolist(),weights_per_bin=pool,standardized=(num/den).mean(1).tolist()),sort_keys=True))
