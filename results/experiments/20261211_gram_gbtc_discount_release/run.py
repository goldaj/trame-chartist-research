from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np,json,hashlib,sys
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
SHORT={'2019-07-03','2019-11-29','2019-12-24','2020-11-27','2020-12-24','2021-11-26'}
ny=ZoneInfo("America/New_York");H=3600;D=24*H
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="b7411e0c43cb8bc9173e58402c2377f32d2bcffd98be35e87167d00370d02fd8"
q=json.loads(raw)["chart"]["result"][0]
v=[(datetime.fromtimestamp(t,ny).date().isoformat(),x) for t,x in zip(q["timestamp"],q["indicators"]["quote"][0]["close"])]
assert len(v)==757 and all(d<"2022-01-01" for d,x in v)
p=Path("input");assert hashlib.sha256(tr.files(p,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=read("H1",p,H);x={int(t):float(c) for t,c in zip(ht,hx[:,3])}
clock=lambda d,h=16:int(datetime.fromisoformat(d).replace(hour=h,tzinfo=ny).timestamp())
from datetime import date
H=3600
xx={int(t):bar for t,bar in zip(ht,hx)}
start=date(2020,12,31);anchor=607039.48515191/638906600
panel=[]
for d,c in v:
    if d<"2021-03-06":continue
    if d in SHORT:panel.append((None,None,None));continue
    t=clock(d);idx=[t-i*H for i in range(24)]
    if not all(i in xx for i in idx):
        panel.append((None,None,None));continue
    vals=np.stack([xx[i] for i in idx]);shares=anchor*(1-.02/365)**((date.fromisoformat(d)-start).days)
    prices=vals[0,3], vals[:,3].mean(),np.average(vals[:,1:4].mean(1),weights=vals[:,4])
    spot,mean,weighted=[c/(.90334236*shares*p)-1 for p in prices]
    panel.append((spot,mean,weighted))
def bounds(row,mode):
    if row[0] is None:return None
    if mode=="spot":return row[0],row[0]
    if mode=="mean":return row[1],row[1]
    aa=np.array(row[1:]);lo=min((aa+1)/1.01-1); hi=max((aa+1)/.99-1)
    return lo,hi
def parse(x,mode):
    armed=False;out=[]
    for i,r in enumerate(x):
        z=bounds(r,mode)
        if z is None:armed=False;continue
        lo,hi=z
        if hi<-.10:armed=True
        if lo>-.05 and armed:
            out.append(i);armed=False
    return out
arms={k:parse(panel,k) for k in ("spot","mean","stress")}
for k,vv in arms.items():
    for i in range(len(panel)+1):assert parse(panel[:i],k)==[t for t in vv if t<i]
o={k:len(v) for k,v in arms.items()}
o.update(valid=sum(z[0] is not None for z in panel),nominal_outside_stress=len(set(arms["mean"])-set(arms["stress"])),spot_outside_stress=len(set(arms["spot"])-set(arms["stress"])), all_same=len(set(arms["spot"])&set(arms["mean"])&set(arms["stress"])))
print(json.dumps(o))
