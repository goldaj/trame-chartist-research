"""D1-552: paired cross-venue audit at both temporal scales."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="1384707b61c9833217c70371007e7a55e8c0f178"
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
    full_bh=dict(zip(ht,hx[:,3]));full_bb=bb;bb=closes(bb);o=t-tr.DAY
    m=np.array([i in bh and j in bh and i in bb and j in bb for i,j in zip(t,o)])
    c,o=t[m],o[m]
    assert len(c)==1533
    x=np.array([100.,101.,102.,95.])
    assert (np.diff(x)>0).sum()==2 and x[-1]<x[0]
    def path(pool):
        return np.array([[pool[i+j*tr.H1] for j in range(25)] for i in o])
    def signs(p):
        r=p[:,1:]/p[:,:-1]
        assert np.allclose(r.prod(axis=1),p[:,-1]/p[:,0],rtol=1e-12,atol=0.)
        return r>1,p[:,-1]>p[:,0]
    u,v=path(full_bh),path(full_bb)
    sh,sd=signs(u);bh_,bd=signs(v)
    np.testing.assert_equal(sd,d["y"][m].astype(bool))
    ne=(sh!=bh_).sum(axis=1); delta=sd!=bd
    assert int(delta.sum())==36
    mad=abs(u[:,-1]/u[:,0]-1)
    def group(mask):
        return dict(n=int(mask.sum()),disagreed=int(delta[mask].sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=sha256(a).hexdigest(),bitstamp_h1_sha256=tr.SOURCE,
      days=len(c), hours=24*len(c), hourly_disagreements=int(ne.sum()),
      daily_disagreements=int(delta.sum()),days_any_hour_disagrees=int((ne>0).sum()),
      by_number_disagreeing_hours={k:group(j) for k,j in (("zero",ne==0),("one",ne==1),("two_or_more",ne>=2))},
      by_abs_daily_return={k:group(j) for k,j in (("lt_0.05_pct",mad<.0005),("ge_0.05_pct",mad>=.0005))},
      majority_hourly_vote_disagrees_daily={"bitstamp":int(((sh.sum(1)>12)!=sd).sum()),"binance":int(((bh_.sum(1)>12)!=bd).sum())},
      majority_hourly_vote_between_venues=int(((sh.sum(1)>12)!=(bh_.sum(1)>12)).sum()),
      no_fit=True,reserve_opened=False)
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":run()
