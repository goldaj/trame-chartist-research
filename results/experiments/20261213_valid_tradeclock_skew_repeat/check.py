import csv,io,sys,json
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from itertools import combinations
from datetime import datetime,timezone
from decimal import Decimal
d1="2021-11-01" in sys.argv[1]
PIN="730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145" if d1 else "b29a2cbbb7338b4033738d61171d4c630b1a0b971369e056e76b61ef5997b7dd"
START=int(datetime(2021,11,1 if d1 else 8,tzinfo=timezone.utc).timestamp()*1000)
levels=(60_000,1000,1)

def choices(a,b):
    for slots in combinations(range(6),3):
        ii,jj=iter(a),iter(b)
        seq=[(0,*next(ii)) if k in slots else (1,*next(jj)) for k in range(6)]
        armed=False;cnt=0
        for side,s,t in seq:
            if side==0: armed=s>0
            else:
                cnt+=int(armed and s>0)
                armed=False
        yield [(side,t) for side,_,t in seq],cnt

def intervals(a,b):
    out=[]
    for st,count in choices(a,b):
        lower=-10**20;upper=10**20
        for (i,t),(j,u) in zip(st,st[1:]):
            if i==0 and j==1: lower=max(lower,t-u)
            if i==1 and j==0: upper=min(upper,u-t)
        if lower<=upper:out.append((lower,upper,count))
    return out
def admissible(rows,d):
    return {c for lo,hi,c in rows if lo<=d and hi>=-d}
a=[(1,START+i) for i in (0,2,4)]
b=[(1,START+i) for i in (1,3,5)]
r=intervals(a,b)
for d in range(10):
    direct=set()
    for delta in range(-d,d+1):
        for st,c in choices(a,b):
            xs=[t+s*delta for s,t in st]
            if xs==sorted(xs):direct.add(c)
    assert direct==admissible(r,d)
assert any({v for lo,hi,v in r if (lo<=-d<=hi or lo<=d<=hi)} < admissible(r,d) for d in range(1,10))
p=Path(sys.argv[1]); assert sha256(p.read_bytes()).hexdigest()==PIN
arr=[( [], [] ) for _ in range(1440)]
prev=[[None,None] for _ in arr]
last=None;n=0
with ZipFile(p) as z, z.open(z.namelist()[0]) as src:
    for row in csv.reader(io.TextIOWrapper(src)):
        if row[0].lower() in ("id","trade_id"):continue
        i,t=int(row[0]),int(row[4])
        assert last is None or (i==last[0]+1 and t>=last[1])
        last=i,t;n+=1;k=(t-START)//60_000
        assert 0<=k<1440 and row[5].lower() in ("true","false")
        side=int(row[5].lower()=="true")
        a=arr[k][side]
        if len(a)==3:continue
        x=Decimal(row[1]); old=prev[k][side]
        if old is not None and x!=old:
            a.append((1 if x>old else -1,t))
        prev[k][side]=x
ds=(0,1,5,20,100)
counts=[0]*len(ds);wider=counts.copy();escaped=counts.copy();edge_miss=counts.copy()
strata=[[0,0] for _ in range(4)]
for a,b in arr:
    assert min(len(a),len(b))==3
    r=intervals(a,b)
    baseline=admissible(r,0);prev=baseline
    times=[t for _,t in a+b]; span=max(times)-min(times)
    s=sum(span>t for t in (50,250,1000))
    strata[s][0]+=1;strata[s][1]+=len(admissible(r,100))>1
    for i,d in enumerate(ds):
        now=admissible(r,d)
        assert prev<=now
        counts[i]+=len(now)>1;wider[i]+=baseline<now
        escaped[i]+=any(t//60_000!=(t+q)//60_000 for _,t in b for q in (-d,d))
        endpoints={c for lo,hi,c in r if (lo<=-d<=hi or lo<=d<=hi)}
        edge_miss[i]+=endpoints<now
        prev=now
assert n==(1472636 if d1 else 2349581)
assert d1 or counts[0]==9
print(json.dumps(dict(offset=ds,ambiguous=counts,wider=wider,bucket_shift_possible=escaped,endpoint_misses=edge_miss, strata=strata)))
