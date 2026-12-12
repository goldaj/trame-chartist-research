import csv,gzip,hashlib,sys,json
from datetime import datetime,timezone
from collections import Counter
from pathlib import Path
pins={"2019-08-01":"113080df6e601fb51570bdda8d4ac4c7bb50f739d70ede0e12c14f8429ce74b0","2020-03-01":"78a06b8669e755d9d53cf108b60486eb05f2ea8eff5e7b613bdc25005ac08c1a","2021-06-01":"3f4640282880d82e68ca83c4235c964977fdb9ef0d819a69d6bbd8ecf0720d04"}
H=3600*10**6
months={m:i+1 for i,m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}
def expiry(s):
    return datetime(2000+int(s[-2:]),months[s[-5:-2]],int(s[:-5]),tzinfo=timezone.utc).date()
def sig(x):return (x>0)-(x<0)
def parse(rs):
    pending=None;emits=[]
    for i,(a,b) in enumerate(rs):
        if a is None or b is None:pending=None;continue
        if pending is not None and i-pending>3:pending=None
        if a*b<0 and pending is None:pending=i
        elif a==b!=0 and pending is not None:
            emits.append((i,a,i-pending));pending=None
    return emits
assert parse([(1,-1),(0,1),(1,-1),(1,1)])==[(3,1,3)]
assert parse([(1,-1),(1,-1),(0,1),(0,1),(1,1)])==[]
assert parse([(1,-1),(None,1),(1,1)])==[]
assert parse([(1,-1),(1,1)]) and not parse([(0,0),(1,1)])
out={}
for d,sha in pins.items():
    p=Path(sys.argv[1])/(d+".csv.gz");assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    day=datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    s=int(day.timestamp())*10**6
    h=[[0,0] for _ in range(24)];obs=[[0,0] for _ in range(24)]
    seen=set();skip=0
    with gzip.open(p,"rt",newline="") as f:
        for r in csv.DictReader(f):
            v=r["symbol"].split("-")
            if len(v)!=4 or v[0]!="BTC" or v[-1] not in ("C","P"):continue
            u=int(r["local_timestamp"])
            if not s<=u<s+24*H or (r["symbol"],r["id"]) in seen:continue
            seen.add((r["symbol"],r["id"]));diff=(expiry(v[1])-day.date()).days
            if diff<1:skip+=1;continue
            assert r["side"] in ("buy","sell")
            i,j=(u-s)//H,int(diff>=8)
            h[i][j]+=1 if (r["side"]=="buy")==(v[-1]=="C") else -1
            obs[i][j]+=1
    z=[tuple(sig(k) if n else None for k,n in zip(x,y)) for x,y in zip(h,obs)]
    b=[(z[i][0],z[i-1][1]) for i in range(1,len(z))]
    r0=parse(z);r1=parse(z[1:]);r2=parse(b)
    for i in range(len(z)+1):assert parse(z[:i])==[x for x in r0 if x[0]<i]
    b0={(i,j,k) for i,j,k in r1};b1={(i,j,k) for i,j,k in r2}
    out[d]=dict(excluded_near=skip,covered=sum(None not in x for x in z),covered_fresh23=sum(None not in x for x in z[1:]), covered_lag=sum(None not in x for x in b),fresh24=len(r0),fresh23=len(r1),lag23=len(r2),same_closure=len({x[0] for x in b0}&{x[0] for x in b1}),same_token=len(b0&b1),closure_h={i:sum(j==i for _,_,j in r0) for i in (1,2,3)})
print(json.dumps(out,sort_keys=True))
