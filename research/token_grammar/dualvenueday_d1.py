"""D1-547: cross-venue label audit at daily UTC endpoints."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.dualvenueaudit_h1 import report
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="251dfe0b83ffedfd10ece752153084f175a64916"
def closes(pool):
    return {i:v for i,v in pool.items() if not i%tr.DAY and all(i-j*tr.H1 in pool for j in range(24))}
def run():
    root=Path("daily546");a=(root/"a/private_predictions.npz").read_bytes()
    assert a==(root/"b/private_predictions.npz").read_bytes()
    pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    with np.load(root/"a/private_predictions.npz",allow_pickle=False) as f:
        d={k:f[k] for k in ("t","y","prior","cross","base")}
    t=d["t"];assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bh=closes(dict(zip(ht,hx[:,3])));bb={}
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
        assert not bb.keys()&v.keys();bb.update(v)
    bb=closes(bb);o=t-tr.DAY
    m=np.array([i in bh and j in bh and i in bb and j in bb for i,j in zip(t,o)])
    c,o=t[m],o[m]
    def ep(pool):return np.array([pool[i] for i in c]),np.array([pool[i] for i in o])
    f,g=ep(bh);x,z=ep(bb)
    y=f>g;w=x>z;small=abs(f/g-1)<.0005
    np.testing.assert_equal(y,d["y"][m].astype(bool))
    p=d["prior"][m];q=d["cross"][m];b=d["base"][m]
    def scores(v):
        return {k:float(tr.ba(tr.confusion(yi,v,p).sum(0))) for k,yi in (("bitstamp",y),("binance",w))}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=sha256(a).hexdigest(),bitstamp_h1_sha256=tr.SOURCE,n=len(c),
      missing_counterfactual=int((~m).sum()),label_disagreements=int((y!=w).sum()),
      small_count=int(small.sum()),small_label_disagreements=int((small&(y!=w)).sum()),no_fit=True,reserve_opened=False,
      matched_scores=dict(twin=scores(b),candidate=scores(q)),changes=report(q>p,b>p,y,w,small,np.ones(len(y),bool)))
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":run()
