from pathlib import Path
from datetime import datetime,timezone
import sys,json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
D=86400;H=3600
dt=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
clock=json.loads(Path(sys.argv[1]).read_text())
rows=[x for x in clock if x["gate"]<"2022-01-01"]
gate=np.array([dt(x["gate"]) for x in rows]);assert len(gate)==34
d,pin=tr.daily_record(Path("."),38)
t,y,p,q=[d[k] for k in ("t","y","prior","additive")];o=t-D
assert len(t)==1826 and pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
u,vv=read("H1",Path("input"),H);cx=dict(zip(u,vv[:,3]))
check_midnight(dt("2021-11-07"))
assert all(t0%D==0 and all(t0-j*H in cx for j in range(48)) and bool(z)==(cx[t0]>cx[t0-D]) for t0,z in zip(t,y))
base=q>p;y=y.astype(bool)
idx=np.searchsorted(gate,o,side="right")-1
assert len(y)==1826 and t.max()<dt("2022-01-01")
ba=lambda z:float((z[y].mean()+(~z[~y]).mean())/2)
b=ba(base)
out={}
for n in (1,3,7):
    m=(idx>=1)&(o-gate[np.maximum(idx,0)]<n*D)
    f=m&(base!=y);z=np.where(f,y,base)
    s=ba(z)
    out[n]=dict(n=int(sum(m)),fixed_pos=int(sum(f&y)),fixed_neg=int(sum(f&~y)),
          ceiling=s,share_to_target=(.60-b)/(s-b))
print(json.dumps(dict(base=b,target=.60,out=out),sort_keys=True))
