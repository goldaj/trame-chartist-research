"""Audit causal halving timing on one pinned observer's tape."""
from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar.worldblock_h1_906 import PIN,parse

H=3600_000
HEIGHT=630000

def confirmed(h,a):
    ok=(h[6:]-h[:-6])==6
    m=(h[6:]<640000)
    return h[:-6][ok&m],a[6:][ok&m]+H

def frame(orig,h,seen):
    i=np.searchsorted(seen,orig,side="right")-1
    j=np.maximum(i,1008)
    d=HEIGHT-h[j];sel=(i>=1008)&(d>=1)&(d<=432)&(h[j]-h[j-1008]==1008)
    j=j[sel];distance=d[sel]
    vals={'clock_10_min':distance/6.,'last_day':distance*(seen[j]-seen[j-144])/(144*H),
          'last_week':distance*(seen[j]-seen[j-1008])/(1008*H)}
    return sel,vals

def main():
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert len(book)==72693 and not amb
    h=np.array(sorted(book)); seen=np.array([book[i] for i in h])
    assert (np.diff(seen)>=0).all()
    h,seen=confirmed(h,seen)
    assert (h==HEIGHT).sum()==1
    event=seen[h==HEIGHT][0]
    g=np.arange((seen[1008]//H+1)*H,event,H)
    sel,p=frame(g,h,seen);g=g[sel]
    assert len(g)>36 and g.max()<event
    # Mutating all observations after some forecast origin cannot change its state.
    mid=g[len(g)//2];i=np.searchsorted(seen,mid,side="right")-1
    q,v=frame(np.array([mid]),h[:i+1],seen[:i+1])
    assert q.all()
    for k in p: np.testing.assert_array_equal(v[k][0],p[k][len(g)//2])
    y=(event-g)/H
    out={k:dict(mae_h=float(np.abs(z-y).mean()),median_signed_h=float(np.median(z-y)),
                wrong_24h=int(((z<=24)!=(y<=24)).sum())) for k,z in p.items()}
    print(json.dumps(dict(n=len(y),event_count=1,n_within_24h=int((y<=24).sum()),
                 source_sha256=PIN,results=out),indent=2))


if __name__=="__main__":
    main()
