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
def run(folder,y):
    v,lo,hi=bars(Path(folder)/f"BTCUSD_bitstamp_1min_{y}.csv.gz",y)
    s=Counter();groups=defaultdict(set)
    for t in range(lo+3600,hi+1,3600):
        s["expected"]+=1
        z=[v.get(t-m*300) for m in range(12,-1,-1)]
        if any(a is None for a in z):continue
        s["eligible"]+=1
        w=[(p,0) if vol>old else (0,p) for (_,old),(p,vol) in zip(z,z[1:])]
        pt=(0,0);A=0;returns=[]
        for i,step in enumerate(w,1):
            A+=det(pt,step);pt=(pt[0]+step[0],pt[1]+step[1])
            if i>=4 and pt==(0,0) and A:
                u=w[:i];r=ok(u,A)
                assert abs(A)<=2 or r
                hist=tuple(u.count(k) for k in ((1,0),(-1,0),(0,1),(0,-1),(0,0)))
                groups[(i,A,u[0],u[-1],hist)].add(r)
                returns.append((i,A,r,u))
        if not returns:continue
        s["raw_loop"]+=1
        th=next((x for x in returns if abs(x[1])>2),None)
        ro=next((x for x in returns if x[2]),None)
        s["threshold"]+=int(th is not None);s["robust"]+=int(ro is not None)
        if ro:
            s["same_date_threshold"]+=int(th is not None and th[0]==ro[0])
            if abs(ro[1])==2:
                s["low_area_robust"]+=1
                u=ro[3]
                s["low_area_depends_on_anchor"]+=int(any(not ok(u[k:]+u[:k],ro[1]) for k in range(len(u))))
    s["keys"]=len(groups)
    s["keys_with_both"]=sum(len(v)==2 for v in groups.values())
    return dict(s),groups
a,A=run(sys.argv[1],2020);b,B=run(sys.argv[1],2021)
k=set(A)&set(B)
print(json.dumps({"2020":a,"2021":b,"common_keys":len(k),"common_keys_with_both_each_year":sum(len(A[x])==len(B[x])==2 for x in k)},indent=2))
