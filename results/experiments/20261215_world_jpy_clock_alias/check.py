from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from io import TextIOWrapper
from collections import Counter
import csv, zipfile, json, hashlib, sys
EST=timezone(timedelta(hours=-5))
NY=ZoneInfo('America/New_York')
DIG={2020:'2ce7a9dc44ae0abb24d2142546e237fc34686d9f40b941ea9516a6217d9e8bee',
     2021:'604d3eab8975be93004cdb7161aaafb24dab320136b61c7f686ab9b059babc81'}
M=60
def sign(v): return int(v>0)-int(v<0)
def load(yr):
    p=Path(sys.argv[1])/f'USDJPY-M1-{yr}.zip'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==DIG[yr]
    fixed,wrong={},{}
    bad=set()
    with zipfile.ZipFile(p) as z:
        names=[s for s in z.namelist() if s.endswith('.csv')]
        assert len(names)==1
        with z.open(names[0]) as r:
            for row in csv.reader(TextIOWrapper(r),delimiter=';'):
                s=row[0]
                local=datetime.fromisoformat(f'{s[:4]}-{s[4:6]}-{s[6:8]}T{s[9:11]}:{s[11:13]}:{s[13:]}')
                true=int(local.replace(tzinfo=EST).timestamp())
                alias=int(local.replace(tzinfo=NY).timestamp())
                close=float(row[4])
                assert true%M==0 and close>0
                assert true not in fixed or fixed[true]==(close,true+M)
                fixed[true]=(close,true+M)
                if alias in wrong and wrong[alias][1]!=true+M: bad.add(alias)
                wrong[alias]=(close,true+M)
    for k in bad: wrong.pop(k)
    return fixed,wrong,len(bad)
def word(book,t):
    b=[book.get(x) for x in range(t-121*M,t-M,M)]
    if None in b: return None
    # A clock-fold must not become an artificial return.
    if b[-1][1]-b[0][1]!=119*M: return None
    return ((sign(b[59][0]-b[0][0]),sign(b[-1][0]-b[60][0])),b[-1][1])
out={}
for yr in DIG:
    fixed,wrong,collisions=load(yr)
    counts={'summer':Counter(),'winter':Counter(),'all':Counter()}
    a=int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp())
    z=int(datetime(yr+1,1,1,tzinfo=timezone.utc).timestamp())
    for t in range(a+3*3600,z,3600):
        s='summer' if datetime.fromtimestamp(t,NY).dst() else 'winter'
        f,w,l=word(fixed,t),word(wrong,t),word(fixed,t-3600)
        if f: assert f[1]<=t-M
        if l: assert l[1]<=t-61*M
        for group in ('all',s):
            c=counts[group]
            for k,v in zip(('est','ny','lag'),(f,w,l)):
                c[k]+=int(v is not None)
            if f and w:
                c['pair']+=1
                c['future_any']+=int(w[1]>t)
                c['different']+=int(f[0]!=w[0])
            if f and w and l:
                c['triple']+=1
                c['different_ny_triple']+=int(f[0]!=w[0])
                c['different_lag_triple']+=int(f[0]!=l[0])
                if s=='winter' and w[1]==f[1]: assert f[0]==w[0]
    out[yr]={'alias_collision_minutes_excluded':collisions,'groups':counts}
print(json.dumps(out,indent=2))
