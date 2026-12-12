from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
import numpy as np,json
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
def parse(body,clock,mode):
    heads=[[],[]];mem=[];out=[]
    after=None;start=0
    for i,(v,t) in enumerate(zip(body,clock)):
        if after is None or t!=after+3600:heads=[[],[]];mem=[];start=i
        after=t
        if not v:continue
        z=abs(v);s=1 if v>0 else -1
        if mode=="two":
            closed=len(mem)==2 and max(mem)<z
            mem=(mem+[z])[-2:]
        else:
            lane=heads[int(v>0) if mode=="signed" else 0];n=0
            while lane and lane[-1]<z:lane.pop();n+=1
            lane.append(z);closed=n>=2
        if closed:
            out.append((int(t),s,i-start+1))
            heads=[[],[]];mem=[];start=i+1
    return out
clock=[3600*i for i in range(4)]
assert parse([3,2,-1,4],clock,"signed") and not parse([2,3,-1,4],clock,"signed")
assert parse([3,2,-1,4],clock,"two")==parse([2,3,-1,4],clock,"two")
assert not parse([3,2,-1,4],clock[:3]+[5*3600],"signed")
p=Path("input");assert sha256(tr.files(p,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
t,x=read("H1",p,3600)
cut=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
out={}
for y in (2020,2021):
    m=(t>=cut(f"{y}-01-01"))&(t<cut(f"{y}-02-01"))
    z=np.rint(1e4*np.log(x[m,3]/x[m,0])).astype(int);t0=t[m]
    arms={mode:parse(z,t0,mode) for mode in ("signed","pool","two")}
    indices={k:{v[0] for v in x} for k,x in arms.items()}
    for mode,a in arms.items():
        for j in range(0,len(z)+1,17):assert parse(z[:j],t0[:j],mode)==[v for v in a if v[0]<t0[0]+j*3600]
    out[y]={"n":len(z),"counts":{k:len(v) for k,v in arms.items()},
            "median_duration":{k:median(z[2] for z in v) for k,v in arms.items()},
            "shared":{k:len(v&indices["signed"]) for k,v in indices.items() if k!="signed"}}
print(json.dumps(out,sort_keys=True))
