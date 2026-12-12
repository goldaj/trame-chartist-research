from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
from statistics import median
import math,sys,json
def parse(x,mode):
    a=0;k=None;out=[]
    for i,w in enumerate(x):
        if mode=="unit":w=int(w>0)-int(w<0)
        if k is None:
            if w>0:k=i;a=w
            continue
        a+=w
        if a<=0 or (w<=0 and mode=="first"):
            out.append((k,i));k=None;a=0
    return out,k
assert parse([3,3,-1,-5],"area")[0]==[(0,3)]
assert parse([3,3,-5,-5],"area")[0]==[(0,3)]
assert parse([3,3,-7,-5],"area")[0]==[(0,2)]
assert len({tuple(parse(p,"unit")[0]) for p in ([3,3,-1,-5],[3,3,-7,-5])})==1
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="def7d70cc558ccd52880cf6aa651fde5f0fd73213c824b0aff8873106ab750e4"
rows=json.loads(raw)
adv=timedelta(days=1); limit=date(2022,1,1)
d=[(date.fromisoformat(t)+adv,round(10**4*math.log(a/b))) for t,a,b in rows if date.fromisoformat(t)+adv<limit]
assert len(d)==2077 and all(a[0]<b[0] for a,b in zip(d,d[1:]))
x=[z[1] for z in d]
g={mode:parse(x,mode) for mode in ("first","unit","area")}
d0={b for a,b in g["area"][0]};d1=dict(g["area"][0]);res={}
for k,(e,last) in g.items():
    for i in range(len(x)+1):
        assert parse(x[:i],k)[0]==[z for z in e if z[1]<i]
    w=dict(e);joint=w.keys()&d1.keys()
    res[k]=dict(found=len(e),duration=median(b-a+1 for a,b in e),
        shared_end=len(d0&{b for a,b in e}),
        shared_start=len(joint),median_end_before_area=median(d1[i]-w[i] for i in joint),unclosed=int(last is not None))
print(json.dumps(res,sort_keys=True))
