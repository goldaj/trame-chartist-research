import csv,gzip,hashlib,sys,json
from collections import Counter,defaultdict,deque
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
sg=lambda x,y:int(x>y)-int(x<y)
def bars(path,y):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==pins[y]
    t0=int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
    te=int(datetime(y+1,1,1,tzinfo=timezone.utc).timestamp())
    v={};prev=-1;a=[]
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert t0<=t<te and t>prev and t%60==0
            prev=t
            if t%300==0:a=[]
            a.append((t,x["open"],x["close"],x["volume"]))
            if t%300==240 and len(a)==5 and a[0][0]==t-240:
                v[t+60]=(sg(Decimal(x["close"]),Decimal(a[0][1])),sum(Decimal(z[3]) for z in a))
    return v,t0,te
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def ok(w,A):
    return all((A-(det(a,b)+det(a,c)+det(b,c)))*A>0 for a,b,c in zip(w,w[1:],w[2:]))
assert ok([(1,0),(1,0),(-1,0),(0,1),(0,1),(0,-1),(-1,0),(0,-1)],2)
assert not ok([(1,0),(0,1),(-1,0),(0,-1)],2)
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def run(folder,y):
    v,lo,hi=bars(Path(folder)/f"BTCUSD_bitstamp_1min_{y}.csv.gz",y)
    eligible=set();sets=[set() for _ in range(5)]
    for t in range(lo+3600,hi+1,3600):
        z=[v.get(t-m*300) for m in range(12,-1,-1)]
        if any(a is None for a in z):continue
        eligible.add(t)
        w=[(p,0) if vol>old else (0,p) for (_,old),(p,vol) in zip(z,z[1:])]
        pt=(0,0);A=0;th=ro=0
        for i,step in enumerate(w,1):
            A+=det(pt,step);pt=(pt[0]+step[0],pt[1]+step[1])
            if i>=4 and pt==(0,0) and A:
                if not th and abs(A)>2:th=i
                if not ro and ok(w[:i],A):ro=i
                if th and ro:break
        assert not th or (ro and ro<=th)
        if th:sets[0].add(t)
        if ro:sets[1].add(t)
        if th and th==ro:sets[2].add(t)
        if ro and ro!=th:sets[3].add(t)
        if ro and not th:sets[4].add(t)
    return eligible,sets
folder,ar=sys.argv[1:]
maps={y:run(folder,y) for y in (2020,2021)}
assert [list(map(len,maps[y][1]))[:4] for y in (2020,2021)]==[[497,516,496,20],[546,566,545,21]]
assert hashlib.sha256(Path(ar).read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
out={}
with np.load(ar,allow_pickle=False) as g:
    for y in (2020,2021):
        m=(g["t"]>=B(y))&(g["t"]<B(y+1));t,Y,p,q=(g[k][m] for k in ("t","y","prior","cut"));assert len(t) in (8760,8784)
        o=t-3600;Y=Y.astype(bool);truth=(q>p)==Y;w=.5/np.bincount(Y.astype(int))[Y.astype(int)]
        s={"n":len(t),"base":float(w[truth].sum()),"eligible":int(np.isin(o,list(maps[y][0])).sum()),"masks":{}}
        for k,r in zip(("threshold","robust","same_close","robust_distinct_date","new_hours_only"),maps[y][1]):
            z=np.isin(o,list(r));wrong=z&~truth
            s["masks"][k]=dict(n=int(z.sum()),errors=int(wrong.sum()),perfect=float(s["base"]+w[wrong].sum()))
        out[y]=s
print(json.dumps(out,indent=2))
