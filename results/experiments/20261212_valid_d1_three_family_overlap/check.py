import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from contextlib import redirect_stdout
import io
import amp, era, lane
mods=[amp,era,lane]
pin=["0aa33ce2b54481f5ce6abe7045806502bda9d3fb7f2e8b53bbfcb9af969120b1",
 "ddd5c62895d28570499b94c16dab4b6d3c177e742342482e3f827297ba9021c0",
 "d3fdb84a4eef6b6938bee4cf95cc9f2089a0ee2cc19be3e54ebddfc97e5b8ec6"]
cases=[]
for m,p in zip(mods,pin):
 assert sha256(Path(m.__file__).read_bytes()).hexdigest()==p
 orig=m.score
 def capture(t,y,pri,Q):
    cases.append((t,y,pri,Q[0],Q[2]))
    return orig(t,y,pri,Q)
 m.score=capture
 with redirect_stdout(io.StringIO()):m.main()
t,y,pri,q,_=cases[0]
for c in cases:
 assert all(np.array_equal(a,b) for a,b in zip(c[:4],cases[0][:4]))
assert len(y)==1826 and list(np.bincount(y.astype(int)))==[843,983] and t.max()<1640995200
a=q>pri; b=a==y
p=[(x[4]>pri)!=a for x in cases]
fix=np.array([v&~b for v in p]); harm=np.array([v&b for v in p])
assert fix.sum(1).tolist()==[50,2,14] and harm.sum(1).tolist()==[70,9,30]
w=np.where(y,.5/sum(y),.5/sum(~y))
score=lambda flip:float(w@(b^flip))
count=lambda mask:[int(sum(mask&~y)),int(sum(mask&y))]
mat=lambda v:[[count(x&u) for u in v] for x in v]
out=dict(n=len(y),baseline=score(np.zeros_like(y)),repair=mat(fix),harm=mat(harm),
 union_repairs=count(fix.any(0)),union_harms=count(harm.any(0)),oracle=score(fix.any(0)),
 individual=[score(x) for x in p],any=score(np.any(p,axis=0)),majority=score(np.sum(p,axis=0)>=2))
print(json.dumps(out))
