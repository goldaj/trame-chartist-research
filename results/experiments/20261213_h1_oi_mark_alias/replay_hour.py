from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from io import TextIOWrapper
from csv import DictReader,reader
import json
import numpy as np
p=Path('../tmp-h1-oi-unit/BTCUSDT-metrics-2021-11-01.zip')
q=Path('../trame-btc/perpdistance_sources/markPriceKlines-2021-11.zip')
def check(p):
    h=sha256(p.read_bytes()).hexdigest()
    assert h==Path(f'{p}.CHECKSUM').read_text().split()[0]
    return h
pins=[check(a) for a in (p,q)]
with ZipFile(p) as z:
    assert len(z.namelist())==1
    with z.open(z.namelist()[0]) as f: M=list(DictReader(TextIOWrapper(f)))
with ZipFile(q) as z:
    assert z.namelist()==['BTCUSDT-1h-2021-11.csv']
    with z.open(z.namelist()[0]) as f: K=list(reader(TextIOWrapper(f)))
marks={}
for row in K:
    t,e=int(row[0]),int(row[6])
    if t>=1635811200000:break
    assert e==t+3599999 and t%3600000==0
    marks[t]=float(row[4])
assert len(marks)==24
Y=[];A=[];B=[];T=[]
for row in M:
    t=int(datetime.fromisoformat(row['create_time']).replace(tzinfo=timezone.utc).timestamp()*1000)
    if t%3600000 or t-7200000 not in marks:continue
    assert t-3600000 in marks and row['symbol']=='BTCUSDT'
    Y.append(float(row['sum_open_interest_value'])/float(row['sum_open_interest']))
    A.append(marks[t-3600000]); B.append(marks[t-7200000]);T.append(t)
assert np.all(np.diff(T)==3600000)
y,a,b=(np.diff(np.log(v)) for v in (Y,A,B))
def stats(v):
    return {'corr':float(np.corrcoef(v,y)[0,1]),'median_abs_bp':float(1e4*np.median(np.abs(v-y))),'max_abs_bp':float(1e4*np.max(np.abs(v-y))),'within_point01_bp':int((np.abs(v-y)<=1e-6).sum()),'same_sign':int((v*y>0).sum())}
print(json.dumps(dict(n=len(y),pins=pins,prior_mark=stats(a),older_mark=stats(b)),sort_keys=True))
