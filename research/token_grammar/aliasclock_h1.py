"""Strict H+1 archived decision diversity; no model fit."""
from collections import Counter,defaultdict
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar.aliasarchive_d1 import check as check_alias,keys
from research.token_grammar.triscope import END
PROTOCOL="87fa0ce08d833053d3459191c91775eaeece6bbc"
FIELDS=("base","cut","additive")
def match(a,t,y,p,q):
    if not all(k in a for k in ("t","y","prior")):
        return "missing_metadata"
    if not all(np.array_equal(a[k],z) for k,z in (("t",t),("y",y),("prior",p))):
        return "not_same_metadata"
    return next((k for k in FIELDS if k in a and np.array_equal(a[k],q)),
                "no_equal_cut")
def check():
    check_alias();t=np.array([1]);y=np.array([True]);p=np.array([.5]);q=np.array([.6])
    a={"t":t,"y":y,"prior":p,"additive":q,"base":q+1e-14}
    assert match(a,t,y,p,q)=="additive"
    assert match(a,t+1,y,p,q)=="not_same_metadata"
    assert match(a,t,y,p-.01,q)=="not_same_metadata"
    assert match(a,t,y,p,q+1e-10)=="no_equal_cut"
def run(out):
    check();root=Path(".");ref=root/"exotic495/a/private_predictions.npz"
    with np.load(ref,allow_pickle=False) as a:
        t,y,p,q=[a[k] for k in ("t","y","prior","base")]
    assert len(t)==43800 and np.all(np.diff(t)>0) and t.max()<END
    exact=set();rounded=set();decision=defaultdict(set);counts=Counter()
    differs=np.zeros(len(t),int);same=0;included=[]
    for n in range(1,496):
        d=root/f"exotic{n:02}"
        f=next((x for x in (d/"private_predictions.npz",d/"a/private_predictions.npz") if x.is_file()),None)
        if f is None: counts["missing"]+=1;continue
        with np.load(f,allow_pickle=False) as a:
            key=match(a,t,y,p,q)
            if key not in FIELDS: counts[key]+=1;continue
            counts["compatible_"+key]+=1
            included.append((n,sha256(f.read_bytes()).hexdigest()))
            for k in sorted(set(a.files)-{"t","y","prior",key}):
                v=a[k]
                if v.shape!=t.shape or v.dtype.kind!="f" or not np.isfinite(v).all() or np.any((v<0)|(v>1)):
                    continue
                if np.array_equal(v,q) or np.array_equal(v,p):
                    counts["reference_copies"]+=1;continue
                h,g,b=keys(v,p);exact.add(h);rounded.add(g);decision[b].add(n);counts["arms"]+=1
                delta=(v>p)!=(q>p)
                differs+=delta;same+=int(not delta.any())
    assert counts["arms"]>=len(exact)>=len(rounded)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        reference_sha256=sha256(ref.read_bytes()).hexdigest(),compatibility=dict(counts),
        archives_manifest_sha256=sha256(json.dumps(included).encode()).hexdigest(),
        n=len(t),exact_vectors=len(exact),rounded_vectors=len(rounded),
        direction_vectors=len(decision),direction_classes_across_cycles=sum(len(z)>1 for z in decision.values()),
        largest_class_cycles=max(map(len,decision.values())),same_cut_direction_arms=same,
        hours_any_disagreement=int((differs>0).sum()),median_disagreeing_arms=float(np.median(differs)))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
