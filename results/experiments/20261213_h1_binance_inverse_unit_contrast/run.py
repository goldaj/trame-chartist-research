from datetime import datetime,timedelta
from csv import DictReader
from zipfile import ZipFile
from io import TextIOWrapper
from hashlib import sha256
from pathlib import Path
from decimal import Decimal
import json
arr={}
def signs(seq):
    return [tuple((a>b)-(a<b) for a,b in zip(y,x)) for x,y in zip(seq,seq[1:])]
def compare(ds):
    return dict(n=len(ds), unequal=sum(a!=b for a,b in ds), opposite=sum(a*b==-1 for a,b in ds), zero_mismatch=sum((a==0)!=(b==0) for a,b in ds))
for s in ('BTCUSD_PERP','BTCUSDT'):
    path=Path(f'{s}-metrics-2021-11-01.zip')
    digest=sha256(path.read_bytes()).hexdigest()
    assert digest==Path(f'{path}.CHECKSUM').read_text().split()[0]
    with ZipFile(path) as z:
        assert len(z.namelist())==1
        with z.open(z.namelist()[0]) as f:
            rec=list(DictReader(TextIOWrapper(f)))
    t=[datetime.fromisoformat(x['create_time']) for x in rec]
    assert len(t)==288 and t[0].isoformat()=='2021-11-01T00:00:00' and all(b-a==timedelta(minutes=5) for a,b in zip(t,t[1:]))
    assert all(x['symbol']==s for x in rec)
    q=[tuple(Decimal(x[k]) for k in ('sum_open_interest','sum_open_interest_value')) for x in rec]
    assert all(min(x)>0 for x in q)
    m5=signs(q)
    h1=signs([x for k,x in zip(t,q) if k.minute==0])
    arr[s]=dict(digest=digest,m5=compare(m5),h1=compare(h1))
print(json.dumps(arr,sort_keys=True))
