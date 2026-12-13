"""Pair H1-950 and H1-948 frozen forecasts. Print only aggregates."""
from hashlib import sha256
import sys
import json
from pathlib import Path
import numpy as np

def load(fp, digest):
    assert sha256(Path(fp).read_bytes()).hexdigest() == digest
    return np.load(fp, allow_pickle=False)

def analyze(a, b):
    for k in ("t", "y", "prior", "base"):
        np.testing.assert_array_equal(a[k], b[k])
    assert len(a["t"]) == 43800 and np.all(np.diff(a["t"]) > 0)
    assert np.all(a["t"] % 3600 == 0)
    assert a["t"].max() < np.datetime64("2022-01-01", "s").astype(np.int64)
    y = a["y"].astype(bool)
    p = a["prior"]
    base = a["base"] > p
    x = (a["cross"] > p) != base
    z = (b["cross"] > p) != base
    correct = y == base
    arms = {"base":np.zeros(len(y),bool), "ranktear":x,"perguard":z,
            "OR":x|z,"AND":x&z,"oracle":(x|z)&~correct}
    month = a["t"].astype("datetime64[s]").astype("datetime64[M]")
    ix = np.searchsorted(np.unique(month), month)
    assert ix.max()==59
    count = lambda m: np.bincount(ix, weights=m.astype(int), minlength=60)
    n = np.asarray([count(y==c) for c in (0,1)])
    rng = np.random.default_rng(948950)
    draws = rng.integers(0,60,(5000,60))
    out = {}
    for name,m in arms.items():
        now = correct ^ m
        good = np.asarray([count((y==c)&now) for c in (0,1)])
        old = np.asarray([count((y==c)&correct) for c in (0,1)])
        row={"repairs":[int((m&~correct&(y==c)).sum()) for c in (0,1)],
             "harms":[int((m&correct&(y==c)).sum()) for c in (0,1)],
             "balanced_percent":float(100*np.mean(good.sum(1)/n.sum(1)))}
        if name in ("OR","AND"):
            d=(good-old)[:,draws].sum(2)/n[:,draws].sum(2)
            row["CI95_delta_pp"]=np.quantile(100*d.mean(0),[.025,.975]).tolist()
        out[name]=row
    return out

if __name__=="__main__":
    a=load(sys.argv[1],"9c7b07089483285d84dcbc74f1fc10410cd1a3b2698dcf657fb399e52a9f7e69")
    b=load(sys.argv[2],"bd4c1c2114e39e99449e74d26dc202216f817803adab5dce608174bc11e7f957")
    print(json.dumps(analyze(a,b),indent=2))
