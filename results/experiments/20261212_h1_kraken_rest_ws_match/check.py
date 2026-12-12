from datetime import datetime
import json,time
from decimal import Decimal as D
from collections import Counter,defaultdict
from hashlib import sha256
from urllib.request import urlopen
from urllib.parse import urlencode

W=("2019-07-01T12:00:00+00:00",)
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
        end_seen=dates[-1]>=begin+600
        if end_seen:break
    cap=min(begin+600,int(D(next(reversed(rows.values()))[2]))//60*60)
    if end_seen:cap=begin+600
    return [x for x in rows.values() if begin<=D(x[2])<cap],cap,pins,duplicates,end_seen

import csv,gzip,sys
from pathlib import Path
def groups(rows):
    out=defaultdict(list)
    for k,t in rows:out[k].append(t)
    return {k:sorted(v) for k,v in out.items()}
def matched(l,r,tol):
    n=0
    for k,a in l.items():
        b=r.get(k,())
        i=j=0
        while i<len(a) and j<len(b):
            if a[i]+tol<b[j]:i+=1
            elif b[j]+tol<a[i]:j+=1
            else:n+=1;i+=1;j+=1
    return n
def main(path):
    assert sha256(path.read_bytes()).hexdigest()=="760c09841ab6302c4c4756e03516d44bd05d05e58edab89473a653cb025da00a"
    assert matched({"a":[1,1,1]},{"a":[1]},0)==1
    assert matched({"a":[1,3]},{"a":[2,4]},1)==2
    begin=clock(W[0])
    rows,cap,pin,dup,end_seen=fetch(begin)
    if not end_seen:
        print(json.dumps(dict(window=W[0],cutoff_reached=False,rest_partial=len(rows),sha256=pin)))
        return
    rest=[((D(p),D(v),side),D(t)) for p,v,t,side,*_ in rows]
    ws=[]
    with gzip.open(path,"rt",newline="") as f:
        for x in csv.DictReader(f):
            t=D(x["timestamp"])/1_000_000
            if not begin<=t<cap:continue
            if x["side"] not in ("buy","sell"):raise ValueError("ws side")
            ws.append(((D(x["price"]),D(x["amount"]),x["side"][0]),t))
    l,r=groups(rest),groups(ws)
    counts=[matched(l,r,D(tol)) for tol in ["0","0.000001","0.001"]]
    print(json.dumps(dict(window=W[0],cutoff_reached=True,rest=len(rest),ws=len(ws),duplicates_rest=dup,
                rest_sha256=pin,matches=counts,ws_exact_repeat=len(ws)-len(set(ws)))))
if __name__=="__main__":
    try:main(Path(sys.argv[1]))
    except Exception as e: print(type(e).__name__,repr(e),flush=True)
