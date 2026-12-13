import csv,io,sys,json
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from itertools import combinations
from datetime import datetime,timezone
from decimal import Decimal
PIN="b29a2cbbb7338b4033738d61171d4c630b1a0b971369e056e76b61ef5997b7dd"
START=int(datetime(2021,11,8,tzinfo=timezone.utc).timestamp()*1000)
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
        yield [t for _,_,t in seq],cnt

def bucket(a,b):
    p=list(choices(a,b)); out=[]
    assert len(p)==20
    for level in levels:
        cnts=[v for ts,v in p if all(x//level<=y//level for x,y in zip(ts,ts[1:]))]
        out.append(set(cnts))
    assert out[2] and out[2]<=out[1]<=out[0]
    return out,p[0][1]!=p[-1][1]

a=[(1,START+i) for i in (0,2,4)]
b=[(1,START+i) for i in (1,3,5)]
assert bucket(a,b)[0]==[{0,1,2,3},{0,1,2,3},{3}]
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
counts=[0]*3
hidden=0; losses=[0]*2
qualified=0
for a,b in arr:
    if min(len(a),len(b))<3:continue
    qualified+=1
    v,group=bucket(a,b)
    for k,s in enumerate(v):counts[k]+=len(s)>1
    hidden+=len(v[0])>1 and not group
    for k in (0,1):losses[k]+=v[k+1]<v[k]
print(json.dumps(dict(trades=n,qualified=qualified,ambiguous=counts,hidden=hidden,strict_refinement=losses)))
