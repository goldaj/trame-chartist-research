from datetime import date,timedelta
from pathlib import Path
from statistics import median
import math,sys,hashlib,json
def leader(values):
    m=max(values)
    return values.index(m) if m>0 and values.count(m)==1 else None
def relay(arr,mode):
    state=[];out=[];start=0;roll=[]
    for i,(chg,connected) in enumerate(arr):
        if not connected:state=[];roll=[]
        a=leader(chg)
        if a is None:
            state=[];roll=[];continue
        if mode=="rolling":
            roll=(roll+[a])[-3:]
            if len(set(roll))==3:out.append((i,3,tuple(roll)))
            continue
        if not state:state=[a];start=i;continue
        if a==state[-1]:continue
        if a in state or (mode=="strict" and chg[state[-1]]>=0):
            state=[a];start=i;continue
        state.append(a)
        if len(state)==3:out.append((i,i-start+1,tuple(state)));state=[a];start=i
    return out
a=[((2,0,0),True),((-1,2,0),True),((0,-1,2),True)]
b=[((2,0,0),True),((1,2,0),True),((0,1,2),True)]
assert relay(a,"strict")==[(2,3,(0,1,2))] and not relay(b,"strict")
assert relay(a,"open")==relay(b,"open")
assert not relay(a[:2]+[(a[2][0],False)],"strict")
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="4b589238fb020d30ea5cd80c706e9a9541b18518d0f7bb6524df7a92148ff22d"
rows=json.loads(raw)
a=[];last=None
for t,*vv in rows:
    d=date.fromisoformat(t);now=vv[:3];old=vv[3:]
    assert d+timedelta(days=1)<date(2022,1,1)
    con=last is not None and 0<(d-last).days<=4 and old==lastnow
    x=tuple(math.log(v/p) for v,p in zip(now,old))
    a.append((x,con));last=d;lastnow=now
assert len(a)==1247
runs={mode:relay(a,mode) for mode in ("strict","open","rolling")}
for k,v in runs.items():
    for i in range(len(a)+1):assert relay(a[:i],k)==[t for t in v if t[0]<i]
ref={v[0] for v in runs["strict"]}
out={k:dict(n=len(v),median=median(a[1] for a in v),overlap=len({t[0] for t in v}&ref)) for k,v in runs.items()}
out["disconnected"]=sum(not con for x,con in a)
print(json.dumps(out,sort_keys=True))
