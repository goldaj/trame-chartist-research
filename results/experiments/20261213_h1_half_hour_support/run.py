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
P=Path('tmp-h1-cut-pre2017/a.npz')
hh=sha256()
with np.load(P) as z:
    for k0 in ('t','y','prior','cut'):
        hh.update(k0.encode());hh.update(z[k0].tobytes())
    assert hh.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    a,b=z['t'],z['y']
ix=np.searchsorted(t,a)
assert np.array_equal(a,t[ix]) and np.array_equal(b,y[ix]) and len(a)==25391
u=a[:,None]-60*np.array([61,31,1])
g=np.searchsorted(mt,u)
assert np.all(g<len(mt))
m=(mt[g]==u).all(1)&(np.diff(g,axis=1)==30).all(1)
ends=(mp[g[:,0]]==price[j[ix]])&(mp[g[:,2]]==price[k[ix]])
ok=m&ends;z=np.sign(np.diff(mp[g],axis=1)).astype(int)
target=np.sign(price[k[ix]]-price[j[ix]])
assert np.array_equal(target>0,b)
assert np.array_equal(np.sign(mp[g[ok,2]]-mp[g[ok,0]]),target[ok])
yrs=a.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
def stats(v):
    o=v&ok
    return dict(n=int(v.sum()),temporally_complete=int((m&v).sum()),endpoint_agreement=int((o).sum()),nonzero_opposing=int((o&(z[:,0]*z[:,1]<0)).sum()),strict_oppose_first=int((o&(z[:,0]*target<0)).sum()),strict_oppose_last=int((o&(z[:,1]*target<0)).sum()),any_half_flat=int((o&((z==0).any(1))).sum()))
print(json.dumps(dict(overall=stats(np.ones(len(a),bool)),by_year={str(i):stats(yrs==i) for i in np.unique(yrs)}),sort_keys=True))
