from hashlib import sha256
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.bitwitness_h1 import bits,scores
from research.s3r_exotic.cotmargin_h1_272 import source,arm
PROTOCOL="cbdae06a70f3fbce80517457ee459205af2bbab4"
def paired(p,q,y,prior,groups):
    _,g=np.unique(groups,return_inverse=True)
    draws=np.random.default_rng(20261208).integers(g.max()+1,size=(2000,g.max()+1))
    return scores(p,q,y,prior,g,draws)
def run(out):
    x=bits(np.array([.6]),[1])-bits(np.array([.7]),[1])
    assert x[0]>0 and .7>.5 and .6>.5
    folder=Path(".");date,rel,net,pins=source(folder)
    path=Path("daily491/a/private_predictions.npz")
    with np.load(path) as a:
        t,y,prior,p,adj=(a[k] for k in ("t","y","prior","cross","adjustable"))
        assert len(t)==1826 and adj.sum()==1059 and t.max()<tr.END
        ix,_=arm(t-tr.DAY,np.zeros(len(t)),date,rel[1],net)
        editions,block=np.unique(ix[adj],return_inverse=True)
        assert len(editions)==155 and min(editions)>=0
        assert np.array_equal(a["base"][~adj],p[~adj])
        mo=tr.month(t);year=t.astype("datetime64[s]").astype("datetime64[Y]")
        result={}
        for s in ("base","margins","lag"):
            q=a[s];by={}
            for yr in np.unique(year):
                cut=year==yr;l=bits(q[cut],y[cut])-bits(p[cut],y[cut])
                sq=(q[cut]-y[cut])**2-(p[cut]-y[cut])**2
                by[str(yr)]={"count":int(cut.sum()),"bits_gain":float(l.mean()),"brier_gain":float(sq.mean())}
            result[s]=dict(by_year=by,full=paired(p,q,y,prior,mo),
                support_month=paired(p[adj],q[adj],y[adj],prior[adj],mo[adj]),
                support_four_editions=paired(p[adj],q[adj],y[adj],prior[adj],block//4))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_sha256=sha256(path.read_bytes()).hexdigest(),pins=pins,n=1826,adjusted=1059,editions=155,
        blocks=int((block//4).max()+1),results=result),sort_keys=True,indent=2)+"\n")
    for s,r in result.items():
        print(s,r["full"],r["support_four_editions"],r["by_year"])
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
