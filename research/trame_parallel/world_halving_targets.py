"""Sensitivity of countdown errors to the meaning of the event time."""
import json
import numpy as np
from pathlib import Path
from hashlib import sha256
from research.trame_parallel.world_halving_clock import H,HEIGHT,PIN,parse,confirmed,frame
def run():
    raw=Path('exotic393/private/tape.csv').read_bytes();assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert len(book)==72693 and not amb
    h=np.array(sorted(book)); seen=np.array([book[i] for i in h]);assert (np.diff(seen)>=0).all()
    initial,confirm=book[HEIGHT],book[HEIGHT+6]
    h,seen=confirmed(h,seen)
    assert (h==HEIGHT).sum()==1
    guarded=seen[h==HEIGHT][0];assert initial<confirm and guarded==confirm+H
    g=np.arange((seen[1008]//H+1)*H,initial,H)
    sel,eta=frame(g,h,seen);g=g[sel];assert len(g)>36 and g.max()<initial
    out={}
    for label,m in [('seen',initial),('confirmed',confirm),('guarded',guarded)]:
        lead=(m-g)/H
        out[label]=dict(offset_hours=float((m-initial)/H),within24h=int((lead<=24).sum()),clocks={k:dict(mae_h=float(np.abs(p-lead).mean()),wrong_24h=int(((lead<=24)!=(p<=24)).sum())) for k,p in eta.items()})
    return dict(n=len(g),event_count=1,clocks=out,sha256=PIN)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
