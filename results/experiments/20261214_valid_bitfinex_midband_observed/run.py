from collections import defaultdict, Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import median
import datetime as dt,json,sys
cache=Path(sys.argv[1])
raw=(cache/'manifest.json').read_bytes()
assert sha256(raw).hexdigest()=="e598fc72f084842687fbf8ad6b325b4eb72ae927adaf8bc440bbce7e901b9267"
manifest=json.loads(raw); assert len(manifest)==378
out=defaultdict(Counter)
for key,x in manifest.items():
 f=cache/(key+'.json')
 if not f.exists(): continue
 z=f.read_bytes();assert x['valid'] and sha256(z).hexdigest()==x['sha256']
 o=dt.datetime.strptime(key,'%Y%m%dT%H').replace(tzinfo=dt.timezone.utc)
 assert o.year in (2019,2020,2021)
 start=int(o.timestamp()*1000)-17*60000; end=start+720000
 rows=json.loads(z,parse_float=Decimal)
 assert len(rows)==x['rows'] and all(start<=r[1]<end for r in rows)
 anchor=[Decimal(p) for _,t,_,p in rows if t<start+60000]
 for bp in (5,10):
    c=out[f'{o.year}:{bp}'];c['raw']+=1
    if not anchor:c['anchor_missing']+=1;continue
    a=median(anchor)
    v=[(t,-1 if p*10000<a*(10000-bp) else 1 if p*10000>a*(10000+bp) else 0) for _,t,_,p in rows if t>=start+60000]
    times={s:[t for t,q in v if q==s] for s in (-1,0,1)}
    if not times[-1] or not times[1]:c['no_range']+=1;continue
    lo,hi=times[-1][0],times[1][0]
    if lo==hi:c['outer_tie']+=1;continue
    l,r=sorted((lo,hi))
    last=times[1 if lo<hi else -1][-1]
    M=times[0]
    if any(l<t<r for t in M):c['mid_strict']+=1
    else:
        c['mid_edge_only' if l in M or r in M else 'mid_none']+=1
        if any(l<t<last for t in M): c['recovered_by_later_opposite']+=1
assert sum(v['raw'] for k,v in out.items() if k.endswith(':5'))==276
print(json.dumps(dict(metrics=out),indent=2))
