from datetime import datetime
import csv,gzip,hashlib,json
from pathlib import Path
from statistics import median
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
B=3600
def token(a,high,low,g=1):
    p=np.flatnonzero(a[:,1]>high);q=np.flatnonzero(a[:,2]<low)
    if not len(p) or not len(q):return None
    h,l=p[0]//g,q[0]//g
    return int(h<l)-int(h>l),int(max(h,l)+1)*g
def agg(a,g):
    v=a.reshape(-1,g,4)
    return np.c_[v[:,0,0],v[:,:,1].max(1),v[:,:,2].min(1),v[:,-1,3]]
a=np.array([[10,13,9,10],[10,10,7,10.]])
assert token(a,11,8)==(1,2) and token(a[::-1],11,8)==(-1,2)
assert (agg(a,2)==agg(a[::-1],2)).all()
assert token(a,11,8,2)==(0,2) and token(a[:1],11,8) is None
out={}
for y,pin in pins.items():
    p=Path(f"input/BTCUSD_bitstamp_1min_{y}.csv.gz")
    assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
    d={}
    with gzip.open(p,"rt",newline="") as g:
        r=csv.reader(g);assert next(r)[:5]==["datetime_utc","open","high","low","close"]
        for z in r:
            if z[0]>=f"{y}-01-08":break
            assert z[0].startswith(f"{y}-01-") and z[0].endswith("+00:00")
            s=int(datetime.fromisoformat(z[0]).timestamp())
            assert s%60==0 and s not in d
            d[s]=list(map(float,z[1:5]))
    hours={}
    for s in sorted({s//B*B for s in d}):
        rr=range(s,s+B,60)
        if all(z in d for z in rr):hours[s]=np.array([d[z] for z in rr])
    counters=dict(minute_n=len(d),complete_hours=len(hours),matched=0,pairs=0,resolved_1=0,resolved_5=0,body_applicable=0,body_right=0,uniform_right=0)
    minutes=[]
    for k,a in hours.items():
        if k-B not in hours:continue
        p=hours[k-B];up=p[:,1].max();lo=p[:,2].min()
        counters["matched"]+=1
        e=token(a,up,lo);f=token(a,up,lo,5);h=token(a,up,lo,60)
        assert np.array_equal(agg(a,60),agg(agg(a,5),12))
        if e is None:
            assert f is None and h is None;continue
        assert h[0]==0 and f[0] in (0,e[0]) and e[1]<=f[1]<=h[1]
        assert token(a[:e[1]-1],up,lo) is None
        counters["pairs"]+=1;counters["resolved_1"]+=e[0]!=0;counters["resolved_5"]+=f[0]!=0
        if not e[0]:continue
        minutes.append(e[1])
        guess=int(a[-1,3]<a[0,0])-int(a[-1,3]>a[0,0])
        counters["uniform_right"]+=e[0]<0
        if guess:counters["body_applicable"]+=1;counters["body_right"]+=guess==e[0]
    out[y]=dict(**counters,minutes_median=median(minutes),earliest=min(minutes),latest=max(minutes))
print(json.dumps(out,sort_keys=True))
