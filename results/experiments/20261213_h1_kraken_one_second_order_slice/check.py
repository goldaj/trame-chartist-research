import json,sys,collections as C
x=json.load(open(sys.argv[1]));old=json.load(open(sys.argv[2]))
a=x["elements"]; t=[z["timestamp"] for z in a]
lo=1625097600000
assert x["len"]==len(a)<=500 and all(lo<=v<lo+1000 for v in t)
keys={z["uid"] for z in a}; assert len(keys)==len(a)
early={z["uid"] for z in old["elements"] if lo<=z["timestamp"]<lo+1000}
mixed=C.defaultdict(set)
for e in a:
    mixed[e['timestamp']].update(e['event'])
print(json.dumps(dict(n=len(a), distinct=len(set(t)), span_ms=max(t)-min(t) if t else None,
    at_boundary=t.count(lo+1000), backward_steps=[u-v for u,v in zip(t,t[1:]) if u>v], old_same=len(keys&early), old_verifiable=len(early),
    types=C.Counter(k for z in a for k in z['event']),
    mixed_timestamps=sum(len(g)>1 for g in mixed.values()),has_continuation=bool(x.get("continuationToken")))))

