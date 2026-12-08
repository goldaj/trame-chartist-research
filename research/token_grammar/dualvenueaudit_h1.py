"""H1-632: paired label diagnostic, does not change Bitstamp target."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="d208c30b5827b047ff83bc12137fab9cb3ea4c95"
def report(k,v,y,other,small,m):
    ch=k!=v
    groups=dict(all=m,agreement=m&(y==other),disagreement=m&(y!=other),
        small=m&small,large=m&~small)
    out={}
    for name,g in groups.items():
        w=g&ch
        def count(a):
            p=k==a;b=v==a
            return dict(repair=int((w&p&~b).sum()),harm=int((w&~p&b).sum()))
        out[name]=dict(n=int(g.sum()),changed=int(w.sum()),changes_other_label_disagrees=int((w&(y!=other)).sum()),
            bitstamp=count(y),binance=count(other))
    return out
def run():
    root=Path("exotic629")
    a=(root/"a/private_predictions.npz").read_bytes()
    assert a==(root/"b/private_predictions.npz").read_bytes()
    pins=json.loads((root/"a/metrics.json").read_text())["binance_sources"]
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    with np.load(root/"a/private_predictions.npz",allow_pickle=False) as f:
        d={k:f[k] for k in ("t","y","prior","adjustable","cross","rotate","base")}
    t=d["t"];m=d["adjustable"];c=t[m];o=c-tr.H1
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bh=dict(zip(ht,hx[:,3]));bb={}
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
        assert not bb.keys()&v.keys();bb.update(v)
    avail=np.array([i in bh and j in bh and i in bb and j in bb for i,j in zip(c,o)])
    c,o=c[avail],o[avail];m[np.flatnonzero(m)[~avail]]=False
    def endpoints(pool):return np.array([pool[i] for i in c]),np.array([pool[i] for i in o])
    f,g=endpoints(bh);x,z=endpoints(bb)
    y=f>g;w=x>z;small=abs(f/g-1)<.0005
    np.testing.assert_equal(y,d["y"][m].astype(bool))
    p=d["prior"][m];q=d["cross"][m]>p
    pure=np.ones(len(c),bool)
    stats=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=sha256(a).hexdigest(),bitstamp_h1_sha256=tr.SOURCE,
      primary_support=len(c),missing_counterfactual=int((~avail).sum()),label_disagreements=int((y!=w).sum()),
      small_count=int(small.sum()),small_label_disagreements=int((small&(y!=w)).sum()),no_fit=True,reserve_opened=False,
      contrasts={k:report(q,d[k][m]>p,y,w,small,pure) for k in ("base","rotate")})
    print(json.dumps(stats,indent=2,sort_keys=True))
if __name__=="__main__":run()
