"""Audit time matching of cross-asset return clocks under a conservative proxy."""
from collections import Counter
from bisect import bisect_right
from datetime import datetime,time,timezone
from hashlib import sha256
from pathlib import Path
import math,json,sys
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read as candles
from research.trame_parallel.world_sp500_reopen import read,PIN,clock,START,END
def direction(x):
    return int(x>.001)-int(x<-.001)
def audit(path):
    x,_=read(path);dates=sorted(x);clocks=[clock(d) for d in dates]
    root=Path('input');assert sha256(tr.files(root,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,v=candles('H1',root,tr.H1);btc=dict(zip(ts.tolist(),v[:,3].tolist(),strict=True))
    start=int(datetime.combine(START,time(),timezone.utc).timestamp())
    stop=int(datetime.combine(END,time(),timezone.utc).timestamp())
    cuts={'23_to_25_hours':Counter(),'other':Counter()}
    for t in range(start,stop,3600):
        i=bisect_right(clocks,t)-1
        if i<1:continue
        a,b=clocks[i-1:i+1]
        z=cuts['23_to_25_hours' if 23*3600<=b-a<=25*3600 else 'other']
        if not all(q in btc and btc[q]>0 for q in (a,b,t,t-86400)):
            z['missing']+=1;continue
        sp=math.log(x[dates[i]]/x[dates[i-1]])
        u=direction(math.log(btc[b]/btc[a])-sp)
        w=direction(math.log(btc[t]/btc[t-86400])-sp)
        z['rows']+=1;z['different']+=u!=w;z['opposite']+=u*w<0
        z['exact_window']+=t==b and t-86400==a
        assert t!=b or t-86400!=a or u==w
    return dict(cuts=cuts,sp500_sha256=PIN,btc_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(audit(sys.argv[1]),sort_keys=True,indent=2))
