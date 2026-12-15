from pathlib import Path
from datetime import date
from hashlib import sha256
from decimal import Decimal
from urllib.request import urlopen
from urllib.error import URLError,HTTPError
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
import csv,io,sys,json
root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=True)
pin=Path(sys.argv[2]).read_bytes()
assert sha256(pin).hexdigest()=='c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de'
sym='DCOILBRENTEU';start='2021-05-24'
days=[f'2021-06-{i:02}' for i in range(7,12)]
def parse(b,col,lo,hi):
    f=csv.DictReader(io.StringIO(b.decode('utf-8-sig')))
    assert f.fieldnames in [['observation_date',col],['DATE',col]]
    d={}
    for x in f:
        k=x[f.fieldnames[0]]
        v=x[col]
        assert lo<=k<=hi
        if not v or v=='.': continue
        assert k not in d
        d[k]=Decimal(v)
    return d
ref=parse(pin,sym,'2015-01-01','2021-12-24')
def fetch(d):
    p=root/f'{d}.csv'
    if not p.exists():
        url='https://alfred.stlouisfed.org/graph/alfredgraph.csv?'+urlencode(dict(id=sym,vintage_date=d,cosd=start,coed=d))
        try:
            with urlopen(url,timeout=10) as r:b=r.read(80001)
        except (URLError,TimeoutError) as e:
            return dict(error='http',status=e.code) if isinstance(e,HTTPError) else dict(error=type(getattr(e,'reason',e)).__name__)
        if len(b)>80000:return dict(error='response_too_large')
        p.write_bytes(b)
    b=p.read_bytes()
    try:out=parse(b,sym+'_'+d.replace('-',''),start,d)
    except (AssertionError,ValueError,TypeError) as e:return dict(error=type(e).__name__,sha256=sha256(b).hexdigest())
    return out,sha256(b).hexdigest()
with ThreadPoolExecutor(max_workers=4) as ex: raw=list(ex.map(fetch,days))
out={};prev=None
for d,z in zip(days,raw):
    if isinstance(z,dict):out[d]=z;continue
    V,h=z
    latest=max(V,default=None)
    gap=(date.fromisoformat(d)-date.fromisoformat(latest)).days if latest else None
    r=dict(n=len(V),latest=latest,day_gap=gap,sha256=h,
       obs_common_with_pinned=len(V.keys()&ref.keys()),diff_values_vs_pinned=sum(V[k]!=ref[k] for k in V.keys()&ref.keys()))
    if prev is not None:
        r['new_dates']=sorted(V.keys()-prev.keys())
        r['removed']=len(prev.keys()-V.keys())
        r['revised']=sum(V[k]!=prev[k] for k in V.keys()&prev.keys())
    e={k for k in ref if start<=k<d}; gap_keys=sorted(e-V.keys())
    r['naive_one_day_premature_count']=len(gap_keys)
    r['naive_premature_latest']=max(gap_keys,default=None)
    assert all(k<=d for k in V)
    out[d]=r;prev=V
print(json.dumps(out,indent=2))
