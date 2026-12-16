import hashlib, json, pathlib, sys, time
from datetime import datetime, timezone, timedelta
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from urllib.parse import urlencode
import numpy as np
from math import isfinite
root=pathlib.Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=True)
anchor=pathlib.Path(sys.argv[2])
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(anchor.read_bytes())=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(anchor,allow_pickle=False) as d:t=d['t']
assert t.max()<1640995200 and len(t)==43800
H=3600
summary={};valid_all={}
for yr in (2020,2021):
 for mo in (7,10):
    start=datetime(yr,mo,1,tzinfo=timezone.utc);end=start+timedelta(days=14)
    B={}; conflict=set(); bins=[]
    for j,(left,right) in enumerate([(0,168),(167,336)]):
        a,b=start+timedelta(hours=left),start+timedelta(hours=right)
        key=f'{yr}-{mo:02d}-{j}'; path=root/(key+'.json')
        if not path.exists():
            u='https://api.exchange.coinbase.com/products/BTC-USD/candles?'+urlencode({'start':a.isoformat(),'end':b.isoformat(),'granularity':3600})
            for trial in range(2):
                try:
                    with urlopen(Request(u,headers={'Accept':'application/json','User-Agent':'TRAME-historical-audit'}),timeout=10) as f:
                        raw=f.read()
                    decoded=json.loads(raw)
                    if not isinstance(decoded,list):raise ValueError('unexpected candle response type')
                    path.write_bytes(raw)
                    break
                except (URLError, TimeoutError, ValueError) as e:
                    retry=trial==0 and (not isinstance(e, HTTPError) or e.code in (408,429,500,502,503,504))
                    if not retry:raise
                    time.sleep(60)
            time.sleep(2)
        raw=path.read_bytes();rows=json.loads(raw)
        lo,hi=int(start.timestamp()),int(end.timestamp())
        malformed=0; outside=0; duplicates=0
        for row in rows:
            if len(row)!=6:
                malformed+=1; continue
            tm,low,high,op,close,volume=row
            if type(tm) is not int or tm%H or not all(isinstance(z,(int,float)) and isfinite(z) for z in row[1:]) or not (0<low<=close<=high and low<=op<=high and volume>=0):
                malformed+=1; continue
            if not lo<=tm<hi:
                outside+=1;continue
            if tm in conflict:continue
            if tm in B:
                duplicates+=1
                if row!=B[tm]:
                    B.pop(tm);conflict.add(tm)
                continue
            B[tm]=row
        bins.append({'request':key,'sha256':sha(raw),'rows':len(rows),'malformed':malformed,'outside_window':outside,'overlap_seen':duplicates})
    marks=set(tm+H for tm in B); eligible=sum(all(o-H*k in marks for k in range(1,12)) for o in t-H)
    valid_all.update(B)
    summary[f'{yr}-{mo:02d}']={'qualified_starts':len(B),'gaps_or_quarantined':336-len(B),'conflicts':len(conflict),'new_possible_origins':int(eligible),'files':bins}
assert len(valid_all)==sum(o['qualified_starts'] for o in summary.values())
print(json.dumps(summary,indent=2,sort_keys=True))
