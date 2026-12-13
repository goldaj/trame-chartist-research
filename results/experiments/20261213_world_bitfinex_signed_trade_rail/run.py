import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter, defaultdict
from decimal import Decimal
def run(folder):
    folder=Path(folder); out={}
    for d in ('2017-10-02','2019-01-03','2021-07-01'):
        s=int(datetime.fromisoformat(d+'T00:43:00').replace(tzinfo=timezone.utc).timestamp()*1000)
        status=(folder/(d+'.status')).read_text().split();r=dict(transport=status)
        out[d]=r
        if status[0]!='200' or status[-1]!='0':continue
        b=(folder/(d+'.json')).read_bytes()
        z=json.loads(b,parse_float=Decimal)
        assert isinstance(z,list) and len(z)<=10000 and all(len(w)==4 for w in z)
        ids=set(); epochs=defaultdict(list);prev=0;outside=0
        for i,t,a,p in z:
            assert isinstance(i,int) and isinstance(t,int) and p>0 and a
            assert prev<=t;prev=t
            ids.add(i);epochs[t].append(a>0);outside+=not(s<=t<s+720000)
        assert not outside
        r.update(dict(sha256=hashlib.sha256(b).hexdigest(),events=len(z),unique_ids=len(ids),active_minutes=len({t//60000 for t in epochs}),
          ties=sum(len(x)>1 for x in epochs.values()),mixed=sum(len(set(x))>1 for x in epochs.values()),
          maximum_bucket=max(map(len,epochs.values()),default=0),side=Counter(('buy' if x else 'sell') for xs in epochs.values() for x in xs),
          reached_api_cap=len(z)==10000,event_span_ms=max(epochs)-min(epochs) if epochs else 0))
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
