"""Audit whether last-arrival age can detect transcript gaps."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse
H=3600000
def flags(t,heights,a):
    holes=np.flatnonzero(np.diff(heights)!=1)
    left=a[holes];right=a[holes+1]
    obs=np.searchsorted(a,t,side="right")-1
    assert (obs>=0).all()
    gap=((left[None,:]<t[:,None])&(right[None,:]>t[:,None]-H))
    truth=gap.any(1)
    known=(gap&(right[None,:]<=t[:,None])).any(1)
    return truth,known,t-a[obs]
def main():
    h=np.array([1,2,4,5]);a=np.arange(4)*H
    y,k,_=flags(np.array([H+1000,2*H]),h,a)
    assert y.all() and k.tolist()==[False,True]
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert not amb and len(book)==72693
    h=np.array(sorted(book));a=np.array([book[i] for i in h])
    assert (np.diff(a)>=0).all()
    utc=lambda s:int(np.datetime64(s,"ms").astype(int))
    ts=np.arange(max(utc("2020-01-01"),((a[0]+24*H)//H+1)*H),
                 min(utc("2021-01-01"),a[-1]-24*H),H)
    y,k,age=flags(ts,h,a)
    odd=np.flatnonzero(np.diff(h)!=1)
    measures={}
    for minutes in (30,60,120):
        p=k|(age>=60000*minutes)
        measures[str(minutes)]=dict(tp=int((p&y).sum()),fp=int((p&~y).sum()),miss=int((~p&y).sum()))
    print(json.dumps(dict(n=len(ts),number_of_gaps=int(((a[odd]<=ts[-1])&(a[odd+1]>ts[0])).sum()),
             affected_hours=int(y.sum()),known_immediately=int(k.sum()),thresholds=measures,pin=PIN),indent=2,sort_keys=True))
if __name__=="__main__":main()
