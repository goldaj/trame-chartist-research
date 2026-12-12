from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from datetime import datetime,timezone
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict,Counter
import json,sys,math
P=Path(sys.argv[1]);P.mkdir(exist_ok=True)
DAYS=("2019-08-01","2020-03-01","2021-06-01","2021-10-01")
H=3600000
def one(d):
    t0=int(datetime.fromisoformat(d+"T12:00:00+00:00").timestamp()*1000)
    t1=t0+4*H
    url="https://api-pub.bitfinex.com/v2/trades/fUSD/hist?"+urlencode(dict(limit=2000,start=t0,end=t1-1,sort=1))
    try:
        with urlopen(url,timeout=10) as f:
            assert f.geturl()==url
            raw=f.read(350001)
        assert len(raw)<=350000
        r=json.loads(raw)
        assert isinstance(r,list) and len(r)<=2000
        assert all(len(q)==5 for q in r)
        ids=set();earlier=0;hours=defaultdict(list);p=Counter()
        for i,t,a,v,dur in r:
            assert i not in ids and t>=earlier and t0<=t<t1 and math.isfinite(a) and math.isfinite(v) and a!=0 and v>=0 and int(dur)==dur
            ids.add(i);earlier=t;hours[t//H].append((abs(a),v,dur));p[dur]+=1
        score={}
        for h,x in hours.items():
            short=[z for z in x if z[2]==2]
            wa=lambda a:sum(a0*v for a0,v,_ in a)/sum(a0 for a0,_,_ in a)
            score[h]=(wa(x),wa(short) if short else None)
        dn=diff=0
        for h,(a,b) in score.items():
            if h-1 not in score or not b or not score[h-1][1]:continue
            u,v=score[h-1];dn+=1;diff+=int((a-u)*(b-v)<0)
        (P/(d+".json")).write_bytes(raw)
        return d,dict(rows=len(r),cap=len(r)==2000,hours=len(hours),short=sum(b is not None for a,b in score.values()),
               periods=len(p),paired_changes=dn,opposite=diff,sha=sha256(raw).hexdigest())
    except Exception as e:
        return d,dict(error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as pool:
    out=dict(pool.map(one,DAYS))
print(json.dumps(out,sort_keys=True))
