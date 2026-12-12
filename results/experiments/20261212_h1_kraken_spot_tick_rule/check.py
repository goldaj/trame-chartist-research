from datetime import datetime
import json,time
from decimal import Decimal as D
from collections import Counter,defaultdict
from hashlib import sha256
from urllib.request import urlopen
from urllib.parse import urlencode

W=("2019-10-16T02:00:00+00:00","2021-11-03T14:55:00+00:00")
NS=10**9
BASE="https://api.kraken.com/0/public/Trades"

def clock(s): return int(datetime.fromisoformat(s).timestamp())
def sgn(d): return int(d>0)-int(d<0)

def fetch(begin):
    cursor=begin*NS; rows={}; duplicates=0; pins=[]; end_seen=False
    for _ in range(2):
        time.sleep(1.2)
        url=BASE+"?"+urlencode(dict(pair="XBTUSD",since=cursor,count=1000))
        with urlopen(url,timeout=12) as res: raw=res.read(512001)
        if len(raw)>512000:raise ValueError("payload too large")
        payload=json.loads(raw,parse_float=D)
        if payload["error"]:raise ValueError("API refusal")
        a=payload["result"]["XXBTZUSD"]
        b=int(payload["result"]["last"])
        if not (cursor<b<(begin+86400)*NS and 0<len(a)<=1000):raise ValueError("cursor or count")
        dates=[D(x[2]) for x in a]
        if not (begin-1<=min(dates)<=max(dates)<min(1640995200,begin+86400)):
            raise ValueError("outside historical envelope")
        pins.append(sha256(raw).hexdigest())
        if dates!=sorted(dates) or any(len(x)!=7 for x in a):raise ValueError("date or schema")
        ids=[int(x[6]) for x in a]
        if ids!=sorted(set(ids)):raise ValueError("page IDs")
        maxid=max(rows,default=-1)
        if ids[-1]<=maxid:raise ValueError("no new ID")
        old=[int(x[6]) for x in a if int(x[6])<=maxid]
        if old and old!=list(rows)[-len(old):]:raise ValueError("non-suffix overlap")
        for x,t in zip(a,dates):
            i=int(x[6])
            if i in rows:
                if x!=rows[i]:raise ValueError("conflicting duplicate")
                duplicates+=1
                continue
            if rows and D(next(reversed(rows.values()))[2])>t:
                raise ValueError("cross-page clock")
            if x[3] not in ("b","s") or D(x[0])<=0 or D(x[1])<=0:raise ValueError("bad row")
            rows[i]=x
        cursor=b
        end_seen=dates[-1]>=begin+3600
        if end_seen:break
    cap=min(begin+3600,int(D(next(reversed(rows.values()))[2]))//60*60)
    if end_seen:cap=begin+3600
    return [x for x in rows.values() if begin<=D(x[2])<cap],cap,pins,duplicates,end_seen

def summarise(rows,begin):
    last=None
    z=0;c=Counter();minutes=defaultdict(lambda:[D(0),D(0)])
    for price,vol,t,side,*_ in rows:
        p=D(price);v=D(vol)
        if last is not None and p!=last:z=sgn(p-last)
        last=p
        if not z:continue
        side=1 if side=="b" else -1
        c["matched"]+=1
        c["different"]+=side!=z
        m=int(D(t)-begin)//60
        minutes[m][0]+=side*v
        minutes[m][1]+=z*v
    return dict(c,matched_minutes=len(minutes),opposed_minutes=sum(sgn(a)*sgn(b)==-1 for a,b in minutes.values()),
                flat_minutes=sum(a==0 or b==0 for a,b in minutes.values()))
if __name__=="__main__":
    for w in W:
        begin=clock(w)
        try:
            rows,cap,pin,dup,end_seen=fetch(begin)
            print(json.dumps(dict(window=w,n=len(rows),full_span=end_seen,closed_minutes=(cap-begin)//60,
                active_minutes=len({int(D(x[2])-begin)//60 for x in rows}),pages=len(pin),dupes=dup,sha256=pin,
                result=summarise(rows,begin))),flush=True)
        except Exception as e:
            print(type(e).__name__,repr(e),flush=True)
            break
