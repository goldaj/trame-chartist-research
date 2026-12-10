"""Audit where reciprocity exchanges correct decisions with direct recurrence."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np

def measure(y,a,b):
    return {str(k):{"n":int((y==k).sum()),
            "reciprocal_only_right":int(((y==k)&(b==y)&(a!=y)).sum()),
            "other_only_right":int(((y==k)&(a==y)&(b!=y)).sum())}
            for k in (0,1)}

def audit(path):
    pack=np.load(path,allow_pickle=False)
    t,y,p=(pack[k] for k in ("t","y","prior"))
    assert (np.diff(t)>0).all() and 1577800000 < t.max() < 1641000000
    assert len(t) in (43800,1826) and np.isfinite(p).all()
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert set(years)==set(range(2017,2022))
    hits={k:pack[k]>p for k in ("base","cross","front_short","reciprocal_long","reciprocal_short")}
    scenarios=(("long_vs_ref","base","reciprocal_long"),("short_vs_ref","base","reciprocal_short"),
               ("long_vs_direct","cross","reciprocal_long"),("short_vs_direct","front_short","reciprocal_short"))
    out={}
    for z,a,b in scenarios:
        ys={str(k):measure(y[years==k],hits[a][years==k],hits[b][years==k]) for k in range(2017,2022)}
        union=measure(y,hits[a],hits[b])
        for c,vals in union.items():
            for n,m in vals.items():assert sum(v[c][n] for v in ys.values())==m
        bal=(np.mean([((c["reciprocal_only_right"]-c["other_only_right"])/c["n"]) for c in union.values()]))
        out[z]={"all":union,"years":ys,"balanced_delta":float(bal)}
    return {"input_sha256":sha256(Path(path).read_bytes()).hexdigest(),"by_comparison":out}

def main(argv):
    a=1; b=0
    assert measure(np.array([a,a,b,b]),np.array([a,b,a,b]),np.array([b,a,b,a]))["1"]["other_only_right"]==1
    print(json.dumps({tag:audit(path) for tag,path in zip(("h1","d1"),argv,strict=True)},indent=2,sort_keys=True))
if __name__=="__main__":main(sys.argv[1:])
