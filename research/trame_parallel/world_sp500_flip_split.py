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

def classify(b0,s0,b1,s1,sign=direction):
    a=sign(b0-s0)
    if a*sign(b1-s1)>=0:return 'no_strict_flip'
    b=a*sign(b1-s0)<0
    s=a*sign(b0-s1)<0
    return ('both_needed','sp_only','btc_only','either')[2*b+s]
def check():
    sign=lambda x:int(x>10)-int(x< -10)
    q=[((-12,0),'btc_only'),((-20,1),'btc_only'),((12,24),'sp_only'),((-12,24),'either'),((0,13),'both_needed'),((0,10),'no_strict_flip')]
    for (b,s),want in q:
        assert classify(12,0,b,s,sign)==want
        assert classify(-12,0,-b,-s,sign)==want

def run(path):
    check()
    x,_=read(path);dates=sorted(x);clocks=list(map(clock,dates))
    root=Path('input');assert sha256(tr.files(root,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,v=candles('H1',root,tr.H1);btc=dict(zip(ts.tolist(),v[:,3].tolist(),strict=True))
    start=int(datetime.combine(START,time(),timezone.utc).timestamp())
    stop=int(datetime.combine(END,time(),timezone.utc).timestamp())
    out=Counter();held=Counter();updated=Counter();seen=defaultdict(set);prev=None
    for t in range(start,stop,3600):
        i=bisect_right(clocks,t)-1
        if i<1 or any(k not in btc or btc[k]<=0 for k in (t,t-86400)):
            prev=None;continue
        b1=math.log(btc[t]/btc[t-86400]);s1=math.log(x[dates[i]]/x[dates[i-1]])
        eps=direction(b1-s1)
        seen[i].add(eps)
        if prev is not None:
            j,a,b0,s0=prev;key='index_held' if i==j else 'index_new'
            out[key+'_pairs']+=1
            out[key+'_opposite']+=a*eps<0
            k=classify(b0,s0,b1,s1)
            assert (k!='no_strict_flip')==(a*eps<0)
            if k!='no_strict_flip':(held if i==j else updated)[k]+=1
        prev=i,eps,b1,s1
    assert held=={'btc_only':2696} and sum(updated.values())==160 and out['index_new_pairs']==1256
    return dict(held=held,updated=updated,pairs=out,observed_intervals=len(seen),both_polarities=sum({-1,1}<=q for q in seen.values()),sp500_sha256=PIN,btc_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
