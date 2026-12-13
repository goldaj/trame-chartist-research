import json,sys,collections
x=json.load(open(sys.argv[1]));a=x["elements"]; t=[z["timestamp"] for z in a]
lo=1625097600000; hi=1625098200000
assert x["len"]==len(a)<=30 and all(lo<=v<hi for v in t) and t==sorted(t)
types=collections.Counter(); offsets=collections.defaultdict(list); bytime=collections.defaultdict(set)
for e in a:
    ts=e['timestamp']
    for k,v in e["event"].items():
        types[k]+=1;bytime[ts].add(k)
        tm=v.get('order',{}).get('timestamp')
        if type(tm) is int: offsets[k].append(ts-tm)
print(json.dumps(dict(n=len(a), distinct=len(set(t)), span_ms=max(t)-min(t),
    types=types, mixed_timestamps=sum(len(g)>1 for g in bytime.values()),
    has_continuation=bool(x.get("continuationToken")), offsets_ms={k:[len(v),min(v),max(v)] for k,v in offsets.items()}),sort_keys=True))

