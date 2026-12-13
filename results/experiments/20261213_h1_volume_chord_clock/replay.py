import csv,gzip,hashlib,sys,json
from collections import Counter,defaultdict,deque
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
sg=lambda x,y:int(x>y)-int(x<y)
def first(w,order=(0,1)):
    debt=[deque(),deque()];c=[[],[]];seen=0;counts=[0]*4
    for i,zz in enumerate(w):
        for a in order:
            z=zz[a]
            if not z:continue
            seen|=1<<a;counts[2*a+(z>0)]+=1
            r=debt[a]
            if r and r[0][1]!=z:
                t,d=r.popleft();c[a].append((t,i,d))
            else:r.append((i,z))
        if seen==3 and not any(debt):
            p=n=0
            for x,y,_ in c[0]:
                for u,v,_ in c[1]:
                    p+=int(x<u<y<v or u<x<v<y)
                    n+=int(x<u<v<y or u<x<y<v)
            k=(i+1,w[0],w[i],tuple(counts),tuple(tuple(sorted((e-s,z) for s,e,z in rail)) for rail in c))
            return k,(p,n)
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
def run(folder,y):
    v,lo,hi=bars(Path(folder)/f"BTCUSD_bitstamp_1min_{y}.csv.gz",y)
    s=Counter();groups=defaultdict(Counter)
    for t in range(lo+3600,hi+1,3600):
        s["expected"]+=1
        leaves=[v.get(t-m*300) for m in range(13,-1,-1)]
        if any(z is None for z in leaves):continue
        s["eligible"]+=1
        w=tuple((leaves[j][0],sg(leaves[j][1],leaves[j-1][1])) for j in range(2,14))
        lag=tuple((leaves[j][0],sg(leaves[j-1][1],leaves[j-2][1])) for j in range(2,14))
        f,g=first(w),first(lag)
        s["real"]+=int(f is not None);s["lag"]+=int(g is not None)
        if f:groups[f[0]][f[1]]+=1
        if f and g:
            s["both"]+=1
            if f[0][0]==g[0][0]:
                s["same_close"]+=1
                s["same_close_different_topology"]+=int(f[1]!=g[1])
    s["keys"]=len(groups)
    s["ambiguous_keys"]=sum(len(g)>1 for g in groups.values())
    s["tokens_in_ambiguous_keys"]=sum(sum(g.values()) for g in groups.values() if len(g)>1)
    return dict(s),groups
fixture=((1,0),(0,1),(-1,0),(0,-1),(1,1))
assert first(fixture)[1]==(1,0) and first(fixture)==first(fixture[:4])==first(fixture,(1,0))
tie=((1,1),(-1,-1),(1,1))
assert first(tie)[1]==(0,0) and first(tie)==first(tie,(1,0))
a,ag=run(sys.argv[1],2020);b,bg=run(sys.argv[1],2021)
c=set(ag)&set(bg)
print(json.dumps({"2020":a,"2021":b,"keys_shared":len(c),"shared_ambiguous_both":sum(len(ag[k])>1 and len(bg[k])>1 for k in c)},indent=2))
