import json,sys
from itertools import combinations
from pathlib import Path
from hashlib import sha256
from collections import defaultdict

def extract(x):
    if not isinstance(x,dict):return
    if isinstance(x.get("n"),int) and x["n"]>=50 and isinstance(x.get("scores"),dict):
        vals=list(x["scores"].items())
        clean=[tuple(float(z) for z in v[:2]) for k,v in vals if k not in ("CUT","TWIN") and isinstance(v,list) and len(v)>=2 and all(isinstance(z,(int,float)) for z in v[:2])]
        if len(clean)>=2:yield (x["n"],tuple(clean))
    for k,v in x.items():
        # Do not parse source leaves, stamps or hidden per-case artifacts.
        if k not in ("sources","predictions","prices","source_scores","tape"):
            yield from extract(v)
def run(args):
    groups=defaultdict(set); lengths={}; sha={}
    for s in args:
        label,f=s.split("=",1)
        raw=Path(f).read_bytes()
        data=json.loads(raw)
        sha[label]=sha256(raw).hexdigest()
        signatures=set(extract(data))
        lengths[label]=len(signatures)
        for g in signatures:groups[g].add(label)
    links=defaultdict(list)
    for (n,v),owners in groups.items():
        for sa,sb in combinations(sorted(owners),2):
            links[(sa,sb)].append(dict(n=n,width=len(v)))
    return dict(files=len(args),signatures=lengths,collisions=[dict(pair=p,shared=sorted(v,key=lambda x:(x["n"],x["width"]))) for p,v in sorted(links.items())],inputs=sha)
def fixtures():
    def e(v):return set(extract({"n":80,"scores":v}))
    a={"TWIN":[.54,.25],"x":[.6,.24],"y":[.5,.26]}
    b={"TWIN":[.54,.25],"test":[.6,.24],"control":[.5,.26]}
    assert e(a)==e(b)
    b["control"]=[.55,.25]
    assert e(a)!=e(b)
if __name__=="__main__":
    fixtures()
    print(json.dumps(run(sys.argv[1:])))
