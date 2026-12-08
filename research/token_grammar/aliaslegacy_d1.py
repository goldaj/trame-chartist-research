"""Strict audit of archived aliases including legacy additive reference."""
from collections import Counter,defaultdict
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
PROTOCOL="41defb1b1ad2d71bfe4a5454dd57377eb9e2683b"

def keys(v,p):
    z=np.asarray(v,dtype="<f8").copy();z[z==0]=0
    return (sha256(z.tobytes()).hexdigest(),
            sha256(np.round(z,12).tobytes()).hexdigest(),
            np.packbits(z>p).tobytes())
def valid(a,bk,t,y,p,q):
    return (all(np.array_equal(a[k],z) for k,z in (("t",t),("prior",p),(bk,q)))
            and ("y" not in a or np.array_equal(a["y"],y)))
def check():
    t=np.array([1]);y=np.array([True]);p=np.array([.5]);q=np.array([.6])
    a={"t":t,"y":y,"prior":p,"additive":q}
    assert valid(a,"additive",t,y,p,q)
    assert not valid(a,"additive",t+1,y,p,q)
    assert not valid(a,"additive",t,y,p,q+1e-14)

    p=np.array([.5])
    x=keys([.6],p);z=keys([.7],p)
    assert x[:2]!=z[:2] and x[2]==z[2]
    x=keys([.5+1e-14],p);z=keys([.5-1e-14],p)
    assert x[1]==z[1] and x[2]!=z[2]
def run(out):
    check(); root=Path(".")
    ref=root/"daily407/a/private_predictions.npz"
    with np.load(ref,allow_pickle=False) as a:
        t,y,p,q=[a[k] for k in ("t","y","prior","base")]
    assert len(t)==1826 and np.all(np.diff(t)>0)
    assert t.max()<np.datetime64("2022-01-02","s").astype(int)
    # Dataset excludes labels after the last 2017–21 session, whose close can be midnight Jan 1.
    exact=set();rounded=set();decision=defaultdict(set);counts=Counter()
    by_form=defaultdict(set)
    differs=np.zeros(len(t),int);same=0; included=[]
    for n in range(1,408):
        d=root/f"daily{n:02}"
        fs=(d/"private_predictions.npz",d/"a/private_predictions.npz")
        f=next((x for x in fs if x.is_file()),None)
        if f is None: counts["missing"]+=1;continue
        with np.load(f,allow_pickle=False) as a:
            bk="base" if "base" in a else "additive"
            if not all(k in a for k in ("t","prior",bk)): counts["missing_keys"]+=1;continue
            if not valid(a,bk,t,y,p,q):
                counts["incompatible_"+bk]+=1;continue
            counts["compatible_"+bk]+=1; included.append((n,sha256(f.read_bytes()).hexdigest()))
            for k in sorted(set(a.files)-{"t","y","prior",bk}):
                v=a[k]
                if v.shape!=t.shape or v.dtype.kind!="f" or not np.isfinite(v).all() or np.any((v<0)|(v>1)):
                    continue
                if np.array_equal(v,q): counts["equal_twin_vector"]+=1;continue
                h,g,b=keys(v,p)
                exact.add(h);rounded.add(g);decision[b].add(n);counts["arms"]+=1
                counts["arms_"+bk]+=1;by_form[bk].add(b)
                delta=(v>p)!=(q>p)
                differs+=delta
                same+=int(not delta.any())
    assert counts["arms"]>=len(exact)>=len(rounded)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        reference_sha256=sha256(ref.read_bytes()).hexdigest(),compatibility=dict(counts),
        archives_manifest_sha256=sha256(json.dumps(included).encode()).hexdigest(),
        n=len(t),exact_vectors=len(exact),rounded_vectors=len(rounded),
        direction_vectors=len(decision),direction_classes_across_cycles=sum(len(z)>1 for z in decision.values()),
        only_legacy=len(by_form["additive"]-by_form["base"]),
        only_canonical=len(by_form["base"]-by_form["additive"]),
        shared_decisions=len(by_form["base"]&by_form["additive"]),
        largest_class_cycles=max(map(len,decision.values())),same_twin_direction_arms=same,
        days_any_disagreement=int((differs>0).sum()),median_disagreeing_arms=float(np.median(differs)))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
