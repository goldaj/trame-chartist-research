"""Count polarity changes caused while the index observation is unchanged."""
from collections import Counter,defaultdict
from bisect import bisect_right
from datetime import datetime,time,timezone
from hashlib import sha256
from pathlib import Path
import math,json,sys
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read as candles
from research.trame_parallel.world_sp500_reopen import read,PIN,clock,START,END
from research.trame_parallel.world_sp500_elapsed import direction

def run(path):
    x,_=read(path);dates=sorted(x);clocks=list(map(clock,dates))
    root=Path('input');assert sha256(tr.files(root,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,v=candles('H1',root,tr.H1);btc=dict(zip(ts.tolist(),v[:,3].tolist(),strict=True))
    start=int(datetime.combine(START,time(),timezone.utc).timestamp())
    stop=int(datetime.combine(END,time(),timezone.utc).timestamp())
    out=Counter();seen=defaultdict(set);prev=None
    for t in range(start,stop,3600):
        i=bisect_right(clocks,t)-1
        if i<1 or any(k not in btc or btc[k]<=0 for k in (t,t-86400)):
            prev=None;continue
        eps=direction(math.log(btc[t]/btc[t-86400])-math.log(x[dates[i]]/x[dates[i-1]]))
        seen[i].add(eps)
        if prev is not None:
            j,s=prev;key='index_held' if i==j else 'index_new'
            out[key+'_pairs']+=1
            out[key+'_opposite']+=s*eps<0
        prev=i,eps
    return dict(pairs=out,observed_intervals=len(seen),both_polarities=sum({-1,1}<=q for q in seen.values()),sp500_sha256=PIN,btc_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
