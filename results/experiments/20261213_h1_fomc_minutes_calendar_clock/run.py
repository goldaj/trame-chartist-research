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
for n in (3,24):
    z=[i for a,_ in events for i in support(a,n)]
    assert len(set(z))==len(z)
    g=gain(z); counts=[]; gs=[]
    for _ in range(999):
        j=[i for _,choices in events for i in support(rng.choice(choices),n)]
        assert len(set(j))==len(j)
        counts.append(len(j)); gs.append(gain(j))
    result["panels"][n]={"origins":len(z),"err":int(wrong[z].sum()),"perfect":result["base"]+g,"witness_ge":sum(x>=g-1e-14 for x in gs),"witness_n":len(gs),"witness_support_min":min(counts),"witness_support_max":max(counts)}
print(json.dumps(result,indent=2))
