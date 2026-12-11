from urllib.request import urlopen
from decimal import Decimal
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from collections import Counter
import json, hashlib

START, END = 1627862400, 1628035200
assert END < int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
def fetch(job):
    delta, step = job
    a, b = START+delta, END+delta
    url = f'https://futures.kraken.com/api/charts/v1/analytics/PI_XBTUSD/future-basis?since={a}&to={b}&interval={step}'
    try:
        with urlopen(url, timeout=7) as f:
            assert f.geturl() == url
            raw = f.read(500001)
        assert len(raw) <= 500000
        x = json.loads(raw)
        q = x['result']; t = q['timestamp']; v = q['data']['basis']
        assert len(t)==len(v) and t==sorted(set(t))
        if not all(a<=i<=b for i in t):
            return job,{},dict(rejected_outside_bounds=True, n=len(t), sha256=hashlib.sha256(raw).hexdigest())
        return job,{i:Decimal(j) for i,j in zip(t,v) if j is not None},dict(n=len(t), valid=sum(j is not None for j in v), first_offset=t[0]-a if t else None, last_offset=b-t[-1] if t else None, sha256=hashlib.sha256(raw).hexdigest())
    except Exception as e:
        return job,{},dict(error=type(e).__name__,status=getattr(e,'code',None))
with ThreadPoolExecutor(max_workers=4) as pool:
    rows=list(pool.map(fetch,[(0,300),(0,900),(0,3600),(0,14400),(60,3600)]))
data={j:d for j,d,r in rows}
out={str(j):r for j,d,r in rows}
for coarse in (3600,14400):
    for fine in (300,900,3600):
        if fine>=coarse: continue
        for sign in (-1,1):
            pairs=[]
            for t,y in data[0,coarse].items():
                lo=t if sign==1 else t-coarse+fine
                v=[data[0,fine].get(i) for i in range(lo,lo+coarse,fine)]
                if None not in v: pairs.append((y,v))
            signs=Counter()
            for y,v in pairs:
                for label,z in [('first',v[0]),('last',v[-1]),('mean',sum(v)/len(v))]:
                    signs[label]+=abs(y-z)<=Decimal('0.00005')
            out[f'{coarse}/{fine}/{sign}']=dict(complete=len(pairs),agrees=dict(signs))
c,d=data[0,3600],data[60,3600]
out['shift_exact']={'common':len(set(c)&set(d)), 'same':sum(c[k]==d[k] for k in set(c)&set(d))}
print(json.dumps(out,indent=2))
