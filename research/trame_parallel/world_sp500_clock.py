"""Audit the prospective error of indexing S&P closes at same-date UTC midnight."""
from bisect import bisect_right
from datetime import datetime,time,timezone
from collections import Counter
import math,json,sys
from research.trame_parallel.world_sp500_reopen import read,PIN,clock,START,END,NY

def stamp(d,t,tz):return int(datetime.combine(d,t,tz).timestamp())
def audit(path):
    x,blank=read(path);dates=sorted(x)
    naive=[stamp(d,time(),timezone.utc) for d in dates]
    close=[stamp(d,time(16),NY) for d in dates]
    guarded=[clock(d) for d in dates]
    assert all(a<b<c for a,b,c in zip(naive,close,guarded,strict=True))
    moves=[0]+[int(math.log(x[b]/x[a])>.001)-int(math.log(x[b]/x[a])<-.001) for a,b in zip(dates,dates[1:])]
    z={}
    for step in (3600,86400):
        c=Counter()
        for t in range(stamp(START,time(),timezone.utc),stamp(END,time(),timezone.utc),step):
            a,b,d=[bisect_right(x,t)-1 for x in (naive,close,guarded)]
            if d<1:continue
            c["n"]+=1
            c["same_date_vs_regular_close_identity"]+=a!=b
            c["same_date_vs_regular_close_symbol"]+=moves[a]!=moves[b]
            c["regular_close_vs_guarded_identity"]+=b!=d
            c["regular_close_vs_guarded_symbol"]+=moves[b]!=moves[d]
            c["same_date_vs_guarded_symbol"]+=moves[a]!=moves[d]
            c["strict_opposite_vs_guarded"]+=moves[a]*moves[d]<0
        z[step]=dict(c)
    return dict(pin=PIN,results=z)
if __name__=="__main__":print(json.dumps(audit(sys.argv[1]),sort_keys=True,indent=2))
