"""Recompute the equal-weight ensemble and routing ceiling at corrected UTC."""
import json
import sys
import numpy as np


def audit(paths):
    ds = [np.load(x) for x in paths]
    a = ds[0]
    t, y, p, q = (a[k] for k in ("t", "y", "prior", "base"))
    assert y.dtype == bool
    assert len(t) == 1826 and np.all(np.diff(t) == 86400)
    assert str(t[0].astype("datetime64[s]"))[:4] == "2017"
    assert str(t[-1].astype("datetime64[s]"))[:4] == "2021"
    assert all(all(np.array_equal(a[k], b[k]) for k in ("t", "y", "prior", "base")) for b in ds)
    assert len(ds) == 5
    vs = np.stack([z["cross"] for z in ds])
    ref = q > p
    weights = np.where(y, .5 / y.sum(), .5 / (~y).sum())
    def evaluate(v):
        pred = v > p
        return dict(ba=float(weights[pred == y].sum()), brier=float(np.mean((v - y)**2)),
                    flips=int((pred != ref).sum()))
    result = dict(n=len(t), ref=evaluate(q), members=[evaluate(v) for v in vs])
    for key, v in (("replica", vs[:3]), ("extended", vs)):
        flip = ((v > p) != ref).any(axis=0)
        repair = flip & (ref != y)
        gain = float(weights[repair].sum())
        base = result["ref"]["ba"]
        result[key] = dict(mean=evaluate(v.mean(axis=0)), available=int(flip.sum()),
                           repairs=int(repair.sum()), ceiling=base + gain,
                           share_of_gain_required=(.60 - base) / gain if gain else None)
    return result


if __name__ == "__main__":
    print(json.dumps(audit(sys.argv[1:]), sort_keys=True, indent=2))
