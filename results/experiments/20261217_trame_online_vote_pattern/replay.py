#!/usr/bin/env python3
"""Replay a fixed causal vote-pattern policy on the frozen private forecast banks."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np

def utc(year):
    return int(datetime(year, 1, 1, tzinfo=timezone.utc).timestamp())

def replay(t, y, masks, base, step, k, mode):
    counts, totals, j = {}, [0, 0], 0
    score = base.copy()
    alpha = 64 / (1 << k)
    for i, stamp in enumerate(t):
        if stamp < utc(2020):
            continue
        available = int(stamp) - step
        if mode == "frozen":
            available = min(available, utc(2020)-1)
        elif mode == "delay7d":
            available -= 7 * 86400
        while j < i and t[j] <= available:
            label = int(y[j])
            totals[label] += 1
            counts.setdefault(int(masks[j]), [0, 0])[label] += 1
            j += 1
        found = counts.get(int(masks[i]))
        if found is None or sum(found) < 32:
            continue
        a, b = [(found[c]+alpha)/(totals[c]+64) for c in (0, 1)]
        if (base[i] and a >= 1.15*b) or (not base[i] and b >= 1.15*a):
            score[i] = not base[i]
    return score

def balanced(y, good):
    return sum(good[y == c].mean() for c in (0, 1))/2

def paired(y, delta, week, seed=621217):
    rng = np.random.default_rng(seed)
    n = len(y)
    blocks = int(np.ceil(n/week))
    scores = []
    for _ in range(2000):
        indices = ((rng.integers(0,n,blocks)[:,None]+np.arange(week)) % n).ravel()[:n]
        if np.any(y[indices]) and not np.all(y[indices]):
            scores.append(balanced(y[indices], delta[indices]))
    return dict(zip(("p05","p95"), (float(v) for v in np.quantile(scores,[.05,.95]))))

def evaluate(path, baseline, step):
    archive = np.load(path, allow_pickle=False)
    t = archive["t"]; y = archive["y"]; prior = archive["prior"]
    assert t[0] >= utc(2017) and t[-1] < utc(2022)
    assert np.all(np.diff(t)>=step)
    members = [x for x in archive.files if x not in ("t","y","prior","constant")]
    assert len(members) < 64 and baseline in members
    votes = np.array([archive[x]>prior for x in members], dtype=np.uint64)
    assert all(np.isfinite(archive[x]).all() for x in [*members, "prior"])
    masks = ((np.uint64(1)<<np.arange(len(members),dtype=np.uint64))[:,None]*votes).sum(0)
    base = archive[baseline] > prior
    result = {"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"roster":members,"benchmark":baseline,"training_rows":int((t<utc(2020)).sum()),"modes":{}}
    for mode in ("online","frozen","delay7d"):
        pred=replay(t,y,masks,base,step,len(members),mode)
        slices={}
        for name,lo,hi in (("2020",2020,2021),("2021",2021,2022),("pooled",2020,2022)):
            use=(t>=utc(lo)) & (t<utc(hi))
            yt=y[use]; a=base[use]==yt; b=pred[use]==yt
            d=b.astype(int)-a.astype(int)
            row={"n":len(yt),"base":balanced(yt,a),"variant":balanced(yt,b),"lift":balanced(yt,d),"switches":int((a!=b).sum()),"repairs":int((d==1).sum()),"harms":int((d==-1).sum())}
            if name=="pooled":
                row["bootstrap"]=paired(yt,d,7*86400//step)
            slices[name]=row
        result["modes"][mode]=slices
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--h1",type=Path,required=True)
    parser.add_argument("--d1",type=Path,required=True)
    args=parser.parse_args()
    print(json.dumps({"H+1":evaluate(args.h1,"cut",3600),"J+1":evaluate(args.d1,"additive",86400)},indent=2))

if __name__=="__main__":
    main()
