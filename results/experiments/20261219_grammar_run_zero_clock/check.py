import itertools as it
import json
from collections import defaultdict

def run(x):
    last = cur = best = 0
    for v in x:
        cur = (cur + 1 if v == last else 1) if v else 0
        best = max(best, cur)
        last = v
    assert best == max((len(tuple(g)) for v, g in it.groupby(x) if v), default=0)
    return best

groups = defaultdict(list)
for x in it.product((-1, 0, 1), repeat=8):
    pts = (0, *it.accumulate(x))
    active = tuple(v for v in x if v)
    key = (max(pts), min(pts), pts[-1], *(x.count(v) for v in (-1, 0, 1)))
    groups[key].append((x, active, run(x), run(active)))
summary = defaultdict(int)
example = None
for rows in groups.values():
    summary["paths"] += len(rows)
    summary["groups"] += 1
    if len(rows) < 2:
        continue
    summary["groups_multi"] += 1
    p, a = (int(len({row[i] for row in rows}) > 1) for i in (2, 3))
    summary[f"vary_steps{p}_active{a}"] += 1
    partitions = defaultdict(list)
    for row in rows:
        partitions[row[1]].append(row)
    for members in partitions.values():
        assert len({row[3] for row in members}) == 1
        if len(members) < 2:
            continue
        summary["same_active_order_subgroups_multi"] += 1
        if len({row[2] for row in members}) > 1:
            summary["same_active_order_vary_steps"] += 1
            if example is None:
                low, high = (f(members, key=lambda row: (row[2], row[0])) for f in (min, max))
                example = dict(low=low, high=high)
print(json.dumps(dict(summary=summary, example=example), sort_keys=True))
