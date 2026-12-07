"""D1-250: exact decision-vector census of new numbered daily experiments."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.anchormark_d1 import record
from research.s3r_d1.compass_d1 import END
PROTOCOL="7af72e15eb774ef3efd90e8ba253f2d3c8765496"

def classify(v,prior):
    return np.packbits(v>prior).tobytes()

def run(root,out):
    base,pin=record(root,38)
    assert len(base["t"])==1826 and base["t"].max()<END
    p=base["prior"]
    base_dec=base["additive"]>p
    key=classify(base["additive"],p)
    aliases={}
    audit=[]
    threshold=[]
    for n in range(201,250):
        z=root/f"daily{n}"
        manifest=z/"metrics.json"
        if not (z/"private_predictions.npz").exists():
            audit.append(dict(id=n,metrics_sha256=sha256(manifest.read_bytes()).hexdigest() if manifest.exists() else None))
            continue
        a,md=record(root,n)
        for k in ("t","y","prior","additive"):
            np.testing.assert_array_equal(a[k],base[k])
        for k,x in a.items():
            if k in ("t","y","prior") or x.dtype.kind!="f" or x.shape!=p.shape: continue
            assert np.isfinite(x).all() and (0<=x).all() and (x<=1).all()
            sig=classify(x,p)
            flips=int(((x>p)!=base_dec).sum())
            threshold.append(flips)
            aliases.setdefault(sig,[]).append(f"{n}:{k}")
    sizes=[len(v) for v in aliases.values()]
    result=dict(protocol=PROTOCOL,reference_hash=pin,n_days=len(p),numbered_covered=49,archived_cycles=49-len(audit),
      cycles_without_archive=audit,probability_vectors=len(threshold),distinct_binary_profiles=len(aliases),
      distinct_from_twin=len(aliases)-int(key in aliases),aliased_to_exact_twin=len(aliases.get(key,[])),
      fewer_than_one_percent_changed=sum(v<.01*len(p) for v in threshold),
      largest_alias_group=max(sizes),trained=False,
      implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    assert sum(sizes)==len(threshold)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.root,a.out)
