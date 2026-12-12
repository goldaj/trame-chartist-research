from datetime import datetime,timezone
from hashlib import sha256
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import URLError,HTTPError
import json
BASE='https://api.kraken.com/0/public/Trades'
WINDOWS=(('2021-08-13T02:00:00','2021-08-13T06:30:00'),('2021-09-29T07:00:00','2021-09-29T09:00:00'))
def utc(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def audit(d,e):
    start,end=utc(d),utc(e)
    assert end<1640995200
    q=urlencode({'pair':'PAXGUSD','since':str(start*10**9),'count':100})
    with urlopen(BASE+'?'+q,timeout=8) as r:
        raw=r.read(150001)
    if len(raw)>150000:raise ValueError("size")
    j=json.loads(raw)
    if j['error']:return dict(state='Kraken API rejection')
    ob=j['result'];k=set(ob)-{'last'}
    if k!={'PAXGUSD'}:raise ValueError("wrong market")
    obs=[float(row[2]) for row in ob['PAXGUSD']]
    if len(obs)>100 or any(y<x for x,y in zip(obs,obs[1:])) or any(t<start or t>=1640995200 for t in obs):
        raise ValueError("clock/count")
    if not obs or obs[0]>=end:
        return dict(state='no confirmed activity in window',sha=sha256(raw).hexdigest())
    put=[t for t in obs if start<=t<end]
    return dict(state='OK',n=len(put),hour_slots=len({int(t//3600) for t in put}),
        passed_end=obs[-1]>=end,response_count=len(obs),sha=sha256(raw).hexdigest())
if __name__=="__main__":
    out={}
    for d,e in WINDOWS:
        try:out[d[:10]]=audit(d,e)
        except HTTPError as x:out[d[:10]]=dict(state='HTTP '+str(x.code));break
        except (URLError,TimeoutError,KeyError,ValueError) as x:out[d[:10]]=dict(state=type(x).__name__)
        if out[d[:10]]['state']=='Kraken API rejection':break
    print(json.dumps(out,sort_keys=True))
