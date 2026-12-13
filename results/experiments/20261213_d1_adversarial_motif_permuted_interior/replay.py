import csv, hashlib, json, sys
from pathlib import Path
from datetime import datetime, timezone
from itertools import permutations
from functools import lru_cache
from collections import Counter
D=86400
def year(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def q(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def parse(x,pat,k):
    a=[0,100,100]
    for i,c in enumerate(x):
        b=[100,100,100]
        for j,s in enumerate(a):
            for d in (-1,1):
                u=j+int(d==pat[j])
                if u<3:b[u]=min(b[u],s+int(c!=d))
        a=b
        if min(a)>k: return 12-i
    return 0
@lru_cache(None)
def fs(x,k):
    return tuple(parse(x,p,k) for p in ([1,-1,1],[-1,1,-1]))

def main(raw):
    q(raw,"1d2bb5453ccdc136bab52c805065a77922b4c20128e043ac713bfb5368a0c9c9")
    z={}
    with open(raw) as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())+D
            if t>year(2022):break
            assert t%D==0 and t not in z
            a,b=float(r["open"]),float(r["close"])
            z[t]=(int(b>a)-int(b<a)) if float(r["volume"])>0 else 0
    c=Counter(); fractions=[]
    for t in range(year(2021),year(2022),D):
        s=tuple(z.get(t-D-j*D,0) for j in range(11,-1,-1))
        if not all(s):continue
        obs=fs(s,1);c["origins"]+=1
        ns={s[:3]+i+s[-3:] for i in permutations(s[3:-3])}
        assert s in ns and all(v[:3]==s[:3] and v[-3:]==s[-3:] and sum(v)==sum(s) for v in ns)
        out=[fs(v,1) for v in ns];c["permutations"]+=len(out)
        sides=[[int(bool(v[i]))-int(bool(obs[i])) for i in (0,1)] for v in out]
        ch=[a!=0 or b!=0 for a,b in sides]
        create=any(max(v)>0 for v in sides);remove=any(min(v)<0 for v in sides)
        c["can_create"]+=create;c["can_remove"]+=remove;c["can_both"]+=create and remove
        c["any_presence_change"]+=any(ch)
        c["age_only"]+=not any(ch) and any(v!=obs for v in out)
        c["same_everything"]+=all(v==obs for v in out)
        c["min_per_origin"]=min(c.get("min_per_origin",1000),len(out))
        c["max_per_origin"]=max(c["max_per_origin"],len(out))
        fractions.append(sum(ch)/len(out))
    assert c["origins"]==c["any_presence_change"]+c["age_only"]+c["same_everything"]==365
    print(json.dumps(dict(metrics=c,mean_origin_fraction=sum(fractions)/len(fractions)),indent=2))
if __name__=="__main__":main(sys.argv[1])
