import csv,gzip,hashlib,json,sys
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
S="2020-04-24 21:00:00+00:00"
E="2020-04-27 21:00:00+00:00"
def check(path,h):assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==h
def ts(s):return int(datetime.fromisoformat(s).timestamp())
def iso(t):return datetime.fromtimestamp(int(t),timezone.utc).isoformat()
def run(h,day,minute):
    check(h,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
    check(day,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383')
    check(minute,'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532')
    with np.load(h,allow_pickle=False) as f:t=f['t']
    with np.load(day,allow_pickle=False) as f:T=f['t']
    a=ts('2017-01-01T00:00:00+00:00');b=ts('2022-01-01T00:00:00+00:00')
    assert np.array_equal(T,np.arange(a,b,86400))
    assert len(t)==43800 and np.all(t<b)
    gap=np.array(sorted(set(range(a,b,3600))-set(map(int,t))));assert len(gap)==24 and np.all(np.diff(gap)==3600)
    lo=int(gap[0])-3600;hi=int(gap[-1])
    assert lo==ts(S)+86400 and hi==ts(E)-86400
    seen=Counter();pos=set()
    with gzip.open(minute,'rt') as f:
        for r in csv.DictReader(f):
            v=r['datetime_utc']
            if v<S:continue
            if v>=E:break
            x=ts(v); assert x%60==0
            seen[x]+=1
            if float(r['volume'])>0:pos.add(x)
    stats={}
    for name,l,u in (('before',ts(S),lo),('missing_labels',lo,hi),('after',hi,ts(E))):
        q=set(range(l,u,60))
        assert len(q)==1440
        stats[name]=dict(expected=len(q),unique_present=len(q&seen.keys()),duplicates=sum(seen[x]-1 for x in q&seen.keys()),positive=len(q&pos))
    print(json.dumps(dict(gap_closes=[iso(gap[0]),iso(gap[-1])],gap_origin=[iso(lo),iso(hi)],stats=stats),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
