"""Audit whether the estimated halving clock chatters before one event."""
import json
import numpy as np
from pathlib import Path
from hashlib import sha256
from research.trame_parallel.world_halving_clock import H,HEIGHT,PIN,parse,confirmed,frame
def debounce(a):
    s=False;last=False;ans=[]
    for b in a:
        if b==last:s=b
        last=b;ans.append(s)
    return np.array(ans,dtype=bool)
def count(a,truth,lead):
    u=np.diff(np.r_[False,a].astype(int))
    return dict(entries=int((u==1).sum()),withdrawals=int((u==-1).sum()),false_positive=int((a&~truth).sum()),false_negative=int((~a&truth).sum()),first_lead_hours=float(lead[a][0]) if a.any() else None)
def run():
    assert debounce([0,1,1,0,1,0,0]).tolist()==[0,0,1,1,1,1,0]
    raw=Path('exotic393/private/tape.csv').read_bytes();assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert len(book)==72693 and not amb
    h=np.array(sorted(book)); seen=np.array([book[i] for i in h]);assert (np.diff(seen)>=0).all()
    h,seen=confirmed(h,seen)
    assert (h==HEIGHT).sum()==1
    event=seen[h==HEIGHT][0]
    g=np.arange((seen[1008]//H+1)*H,event,H)
    sel,eta=frame(g,h,seen);g=g[sel];lead=(event-g)/H
    assert (np.diff(g)==H).all() and (lead>0).all()
    truth=lead<=24;out={}
    for k,z in eta.items():
        a=z<=24;s=debounce(a)
        for i in (0,len(a)//2,len(a)-1):np.testing.assert_equal(s[:i+1],debounce(a[:i+1]))
        out[k]=dict(raw=count(a,truth,lead),filtered=count(s,truth,lead))
    return dict(n=len(g),true_hours=int(truth.sum()),event_count=1,clocks=out,sha256=PIN)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
