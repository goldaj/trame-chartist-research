from datetime import datetime
import csv,gzip
from hashlib import sha1,sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import SOURCE
H=3600
root=Path('input')
p=Path('exotic719/a/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(p) as o:
    target=o['t_train']
assert len(target)==34320 and np.all(np.diff(target)==H)
start=target-2*H
def utc(x):
    assert x.endswith('+00:00')
    return int(datetime.fromisoformat(x).timestamp())
def records(path):
    with gzip.open(path,'rt',encoding='utf-8',newline='') as f:
        r=csv.reader(f)
        assert next(r)[:6]==['datetime_utc','open','high','low','close','volume']
        yield from r
hp=root/'BTCUSD_bitstamp_hourly_2012-2026.csv.gz'
assert sha256(hp.read_bytes()).hexdigest()==SOURCE
h=np.full(len(start),np.nan)
for row in records(hp):
    t=utc(row[0])
    if t>start[-1]:break
    if t<start[0]:continue
    ix,rem=divmod(t-start[0],H)
    assert rem==0 and np.isnan(h[ix])
    h[ix]=float(row[4])
assert np.isfinite(h).all()
def capture(src,first,last):
    blank=np.zeros((len(start),60),dtype=bool)
    terminal=np.full(len(start),np.nan)
    prev=-1
    for row in src:
        t=utc(row[0])
        assert t%60==0 and t>prev
        prev=t
        if t<first or t>last:continue
        ix,k=divmod((t-first)//60,60)
        assert not blank[ix,k]
        blank[ix,k]=True
        if k==59:terminal[ix]=float(row[4])
    return blank,terminal
test=[['2013-01-31 22:01:00+00:00','0','0','0','5','0'],
      ['2013-01-31 22:59:00+00:00','0','0','0','7','0']]
a,b=capture(test,start[0],start[-1]+59*60)
assert a[0,1] and a[0,59] and b[0]==7 and a.sum()==2
# Source manifest Git blob eefb774ac797ba4bf37eb258ccdaa8108d113973, data commit b57f460fab1afb82705eb813cee2ef4afb1f6848.
files={'BTCUSD_bitstamp_1min_2013.csv.gz': {'size_bytes': 4534716, 'git_blob_sha1': '702a919a687efa81d022a5dc263598568f613262'}, 'BTCUSD_bitstamp_1min_2014.csv.gz': {'size_bytes': 5876556, 'git_blob_sha1': '1543afbd3038f76fea6a4f56a39d3e74d7268943'}, 'BTCUSD_bitstamp_1min_2015.csv.gz': {'size_bytes': 5604297, 'git_blob_sha1': 'bac49cf7a111520c729f325e0cd2f57233032ecc'}, 'BTCUSD_bitstamp_1min_2016.csv.gz': {'size_bytes': 5151558, 'git_blob_sha1': '834ec1fc110bc037009a506b4b717de5326cdb89'}}
assert len(files)==4
def stream():
    for name in sorted(files):
        path=root/name; d=path.read_bytes()
        assert len(d)==files[name]['size_bytes'] and sha1(f'blob {len(d)}\0'.encode()+d).hexdigest()==files[name]['git_blob_sha1']
        yield from records(path)
grid,term=capture(stream(),start[0],start[-1]+59*60)
# The first OOF target uses the previous year's last hours only if its opening lies there.
assert start[0]>=utc('2013-01-01 00:00:00+00:00')
comp=grid.all(1); ok=comp&(abs(1e4*np.log(term/h))<=1)
yr=target.astype('datetime64[s]').astype('datetime64[Y]')
out={}
for y in np.unique(yr):
    w=yr==y
    out[str(y)]=dict(n=int(w.sum()),complete=int(np.sum(w&comp)),terminal_agrees=int(np.sum(w&ok)))
print(json.dumps(dict(years=out,n=len(start),complete=int(comp.sum()),agree=int(ok.sum()),n_missing_minutes=int(grid.size-grid.sum())),sort_keys=True))
