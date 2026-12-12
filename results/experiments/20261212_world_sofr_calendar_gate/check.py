from datetime import date,datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from hashlib import sha256
from sofr_input import HASH
import json,sys
D=timedelta(days=1)
START=date(2021,10,1);END=date(2022,1,1)
FULL={date.fromisoformat('2021-'+s) for s in ('10-11','11-11','11-25','12-24')}
EARLY={date.fromisoformat('2021-'+s) for s in ('11-26','12-23','12-31')}
def session(t,hol):
    x=t+D
    while x.weekday()>=5 or x in hol:x+=D
    return x
def late(t):
    return datetime.combine(t,time(14,30),ZoneInfo('America/New_York')).astimezone(timezone.utc)
def main(p):
    expect={START+timedelta(days=j) for j in range((END-START).days) if (START+timedelta(days=j)).weekday()<5}-FULL
    for s,h in HASH.items():
        b=(p/f'{s.lower()}.json').read_bytes();assert sha256(b).hexdigest()==h
        q=json.loads(b)['refRates'];days={date.fromisoformat(r['effectiveDate']) for r in q}
        assert len(q)==len(days) and days==expect and EARLY<=days
    used=[];diff=[];pinned=[]
    for d in sorted(expect):
        nxt=session(d,FULL);alternative=session(d,set());guard=nxt+D
        if guard>=END:
            print('not admitted',d)
            continue
        if nxt!=alternative:diff.append((d,nxt,alternative))
        used.append((guard-d).days)
        pinned.append(late(nxt).hour)
    from collections import Counter
    print('admissible',len(used),'delays',Counter(used),'corrected weekday rule',[(str(d),str(n),str(b)) for d,n,b in diff],'official afternoon times UTC',Counter(pinned))
if __name__=='__main__':main(Path(sys.argv[1]))
