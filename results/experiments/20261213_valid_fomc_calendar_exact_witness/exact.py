"""Calendar-only diagnostic; no fit or observations outside 2021."""
import calendar, datetime as dt, hashlib, json, pathlib, random, sys
import numpy as np
p=pathlib.Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
d=np.load(p)
u=dt.timezone.utc
stamp=lambda y,m,day,h=0:int(dt.datetime(y,m,day,h,tzinfo=u).timestamp())
tt=d["t"].astype(np.int64)-3600
sel=(tt>=stamp(2021,1,1))&(tt<stamp(2022,1,1))
t=tt[sel]; y=d["y"][sel]
wrong=(d["cut"][sel]>d["prior"][sel])!=(y==1)
assert len(set(t))==len(t) and set(y)=={0,1}
w=np.where(y==1,0.5/sum(y==1),0.5/sum(y==0))
events=[]
for v in json.loads(pathlib.Path(sys.argv[2]).read_text()):
    k=dt.date.fromisoformat(v["release"])
    if k.year!=2021: continue
    h={"EST":20,"EDT":19}[v["zone"]]
    days=[dt.date(k.year,k.month,j) for j in range(1,calendar.monthrange(k.year,k.month)[1]+1)]
    events.append((stamp(k.year,k.month,k.day,h),[stamp(q.year,q.month,q.day,h) for q in days if q.weekday()==k.weekday() and q!=k]))
assert len(events)==len({a for a,_ in events})==7
rng=random.Random(13122026)
result={"cohort":len(t),"base":float(1-w[wrong].sum()),"docs":len(events),"panels":{}}
idx={int(v):i for i,v in enumerate(t)}
def support(a,n):
    return [idx[a+i*3600] for i in range(n) if a+i*3600 in idx]
def gain(inds):
    z=np.asarray(inds,dtype=np.int64)
    return float(w[z[wrong[z]]].sum())
"""Exact conditional enumeration from the frozen H1 FOMC inputs."""
import itertools
from collections import Counter
neg, pos=int(sum(y==0)), int(sum(y==1))
def loss(a,n,k):
    z=support(a+k*3600,n)
    return sum((neg if y[i] else pos) for i in z if wrong[i])
out=[]
for k, n in itertools.product((0,1,2),(3,24)):
    true=sum(loss(a,n,k) for a,_ in events)
    law=Counter({0:1})
    for _, alt in events:
        nxt=Counter()
        for v,c in law.items():
            for a in alt:
                inp=support(a+k*3600,n)
                assert len(inp)==n
                nxt[v+loss(a,n,k)]+=c
        law=nxt
    out.append(dict(extra_h=k,n=n,ge=sum(v for g,v in law.items() if g>=true),total=sum(law.values()),max_null_perfect=result["base"]+max(law)/(2*neg*pos),true_perfect=result["base"]+true/(2*neg*pos)))
print(json.dumps(out,indent=2))
