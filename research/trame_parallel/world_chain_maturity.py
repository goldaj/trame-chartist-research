"""Measure as-of count distortions from waiting for six successors."""
from pathlib import Path
import json
from hashlib import sha256
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse
H=3600000
def words(t,events):
    j=np.searchsorted(events,t,side="right")
    k=np.searchsorted(events,t-H,side="right")
    v=j-k
    return np.digitize(v,[4,8]),v
def main():
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert not amb and len(book)==72693
    h=np.array(sorted(book))
    a=np.array([book[i] for i in h])
    assert (np.diff(a)>=0).all()
    contiguous=(h[6:]-h[:-6])==6
    gaps=np.flatnonzero(np.diff(h)!=1)
    loose=a[:-6][contiguous];confirmed=a[6:][contiguous]+H
    assert np.all(confirmed>=loose+H)
    utc=lambda s:int(np.datetime64(s,"ms").astype(int))
    t=np.arange(max(utc("2020-01-01"),((loose[0]+24*H)//H+1)*H),
                min(utc("2021-01-01"),loose[-1]-24*H),H)
    before=len(t)
    for i in gaps:t=t[(t<a[i]-24*H)|(t>a[i+1]+24*H)]
    c,cv=words(t,confirmed)
    stats={}
    cdist=[int((c==k).sum()) for k in range(3)]
    for lag in (0,1,2):
        v,vn=words(t,loose+lag*H)
        marg=[int((v==k).sum()) for k in range(3)]
        stats[lag]=dict(exact=int((v==c).sum()),marginals=marg,
                   absolute_count_delta=float(abs(vn-cv).mean()),
                   expected_exact_if_independent=sum(x*y for x,y in zip(cdist,marg))/len(t)**2)
    mid=t[len(t)//2]
    q,_=words(np.array([mid]),confirmed[confirmed<=mid])
    assert q[0]==c[len(t)//2]
    print(json.dumps(dict(n=len(t),excluded_hours=before-len(t),height_gaps=len(gaps),source_sha256=PIN,confirm_marginals=cdist,
         confirm_delay_min=np.quantile((confirmed-loose)/60000,[0,.5,.95,1]).tolist(),
         stats=stats),sort_keys=True,indent=2))
if __name__=="__main__":main()
