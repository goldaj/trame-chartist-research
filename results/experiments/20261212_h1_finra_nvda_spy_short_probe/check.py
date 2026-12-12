import csv,io,json
from hashlib import sha256
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from urllib.request import urlopen
from urllib.error import URLError
DATES=('20180801','20210615','20211215','20211216')
WATCH={'NVDA','SPY'}
COLS=['Date','Symbol','ShortVolume','ShortExemptVolume','TotalVolume','Market']
MAX=1024**2
def avail(d):
    t=datetime.strptime(d,'%Y%m%d').replace(hour=18,tzinfo=ZoneInfo('America/New_York'))
    return t.astimezone(timezone.utc).isoformat()
def parse(blob,d):
    lines=blob.decode('ascii').splitlines()
    assert lines[0].split('|')==COLS
    out={}
    for line in lines[1:]:
        if not line or line.isdigit():continue
        row=line.split('|')
        if len(row)!=6:raise ValueError('schema')
        dt,s,x,e,v,_=row
        if dt!=d:raise ValueError('date')
        if s not in WATCH:continue
        x,e,v=map(int,(x,e,v))
        if not 0<=e<=x<=v or not v or s in out:raise ValueError('values')
        out[s]=(x,e,v)
    return out
def fetch(d):
    u='https://cdn.finra.org/equity/regsho/daily/CNMSshvol'+d+'.txt'
    try:
        with urlopen(u,timeout=5) as r: v=r.read(MAX+1)
    except URLError as e:
        return dict(error=getattr(e,'code',type(e).__name__)),{}
    except TimeoutError:
        return dict(error='TimeoutError'),{}
    if len(v)>MAX:return dict(error='size cap'),{}
    pin=sha256(v).hexdigest()
    try:out=parse(v,d)
    except (ValueError,AssertionError) as e:
        return dict(error='invalid format',sha256=pin),{}
    return dict(sha256=pin,present=sorted(out),guardUTC=avail(d)),out
if __name__=='__main__':
    assert avail('20210615')[-14:-9]=='22:00' and avail('20211215')[-14:-9]=='23:00'
    txt='|'.join(COLS)+'\n20211215|NVDA|20|3|40|Q,N\n'
    assert parse(txt.encode(),'20211215')['NVDA']==(20,3,40)
    res={};both=0;bad=0;changed=0;available=0
    for d in DATES:
        res[d],rows=fetch(d)
        both+=int(set(rows)==WATCH)
        available+=len(rows)
        changed+=sum(e>0 for x,e,v in rows.values())
        bad+=sum(x+e>v for x,e,v in rows.values())
    print(json.dumps(dict(dates=res,complete_sessions=both,qualified_rows=available,
        mistaken_ratio_changed=changed,mistaken_ratio_exceeds_unity=bad),sort_keys=True))
