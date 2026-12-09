"""H1-782: transport the unmodified TIC rule to disjoint historical dates."""
from hashlib import sha1,sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import ticrelease_h1 as pilot
from research.token_grammar.wickchoir import summary

PROTOCOL="3febd227ab89255a1a67171f922e35922bb053d3"
CORPUS="0404531b241b4621ba63d3eedfa5b4aa5ccdc3ea"
SOURCE=Path("results/experiments/20261209_s3r_exotic_tictransport/corpus.json")
SEAL="dbd2ddc66ae1f9cddb76cfb2ef420e99e6cc054af4b39583cbc68da46900cae9"
PILOT_CODE="cfb2872aa0c48a79326d4ee3945a8022db2afec65a4f9f972526bb9e62380d7f"

def load_rows(path,sha):
    x=path.read_bytes()
    assert sha1(f"blob {len(x)}\0".encode()+x).hexdigest()==sha
    return json.loads(x)["rows"]

def apply(pilot,seal_path,seal_hash,code_hash,unit,limits,baseline,out,protocol):
    assert sha256(Path(pilot.__file__).read_bytes()).hexdigest()==code_hash
    s=seal_path.read_bytes()
    assert sha256(s).hexdigest()==seal_hash
    models=json.loads(s)
    old=load_rows(pilot.SOURCE,pilot.CORPUS)
    new=load_rows(SOURCE,CORPUS)
    assert len(new)==30 and len(set(v["date"] for v in new))==30 and len(old)==52
    for key in ("date","month"):
        assert not {r[key] for r in new}.intersection(r[key] for r in old)
    f,_=pilot.encode(old);o,feats=pilot.encode(new)
    assert np.all(o>=pilot.LIMIT) and np.all(o+2*unit<tr.END)
    assert not set(np.r_[f,f+unit]).intersection(np.r_[o,o+unit])
    dt,ref=baseline();t,y,p,q=dt
    assert len(t)==limits and t.max()<tr.END
    pred=dict(base=q.copy());observations={}
    for delay in (0,unit):
        a=pilot.pos(t,o+delay+unit)
        observations[str(delay)]={}
        for k,f in feats.items():
            mu,b=(np.array(z) for z in models[str(delay)][k])
            z=np.clip(q[a]+np.clip(.25*((f-mu)@b),-.05,.05),0,1)
            observations[str(delay)][k]=pilot.small(t[a],y[a],p[a],q[a],z)
            pred[k if delay==0 else k+"_delayed"]=q.copy()
            pred[k if delay==0 else k+"_delayed"][a]=z
    obj=dict(protocol=protocol,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        pilot_implementation_sha256=code_hash,seal=seal_hash,corpus_blob=CORPUS,prior_corpus_blob=pilot.CORPUS,
        reference_sha256=ref,observation=observations,
        cross_net_direction_diff={k:int(np.sum((pred['cross'+k]>p)!=(pred['net'+k]>p))) for k in ('','_delayed')},
        pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)

def baseline():
    dt,ref=tr.hourly(Path("."),54)
    return tuple(dt[k] for k in ("t","y","prior","cut")),ref

if __name__=="__main__":
    import sys
    apply(pilot,Path(sys.argv[2]),SEAL,PILOT_CODE,tr.H1,43800,baseline,Path(sys.argv[1]),PROTOCOL)
