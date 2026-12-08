"""Episode influence audit on frozen D1-522 probabilities; no new model."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import industryday_d1 as ind
from research.token_grammar.industrypulse_h1 import releases,state
PROTOCOL="a46f658048b9b08a0e49a1167f122a1c1c5d3803"
def report():
    root=Path("daily522/a");ar=root/"private_predictions.npz"
    doc=json.loads((root/"metrics.json").read_bytes());p=np.load(ar)
    assert doc["protocol"]==ind.PROTOCOL and doc["implementation_sha256"]==sha256(Path(ind.__file__).read_bytes()).hexdigest()
    d,ref=tr.daily_record(Path("."),38);t,y,prior=d["t"],d["y"].astype(bool),d["prior"]
    for k,v in (("t",t),("y",y),("prior",prior),("base",d["additive"])):np.testing.assert_equal(p[k],v)
    at,v,src=releases();assert len(at)==60 and src==doc["source_pins"] and ref==doc["reference_sha256"]
    g=((at+tr.H1)//tr.DAY+1)*tr.DAY
    _,_,live,j=state(t-tr.DAY,g,v,tr.DAY,6)
    np.testing.assert_equal(j,p["edition"]);adj=p["adjustable"]
    assert not (adj&~live).any() and len(np.unique(j[adj]))==doc["adjusted_editions"]==43
    age=(t-tr.DAY-g[j.clip(0)])//tr.DAY
    year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    cross=p["cross"]>prior
    def ba(s,k):
        a,b=s&y,s&~y
        if not (a.any() and b.any()):return None
        return float(.5*(k[a].mean()+(~k[b]).mean()))
    out={}
    for key in ("base","additive","headline"):
        base=p[key]>prior;flip=cross!=base
        def block(s):
            s=s&adj
            return dict(n=int(s.sum()),editions=len(np.unique(j[s])),flip_editions=len(np.unique(j[s&flip])),
                        repairs=int((s&flip&(cross==y)).sum()),damages=int((s&flip&(cross!=y)).sum()),
                        delta_ba=ba(s,cross)-ba(s,base),
                        delta_brier=float((((p["cross"][s]-y[s])**2)-((p[key][s]-y[s])**2)).mean()))
        leave=[block(j!=e)["delta_ba"] for e in np.unique(j[adj])]
        out[key]=dict(all=block(adj),by_age={str(k):block(age//2==k) for k in range(3)},
           by_year={str(k):block(year==k) for k in np.unique(year[adj])},
           without_2020=block(year!=2020),remove_one_edition_min=float(min(leave)),remove_one_edition_max=float(max(leave)))
    assert out["additive"]["all"]["repairs"]+out["additive"]["all"]["damages"]==doc["changed_vs_additive"]
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=sha256(ar.read_bytes()).hexdigest(),reference_sha256=ref,arms=out)
if __name__=="__main__":
    print(json.dumps(report(),sort_keys=True,indent=2))

