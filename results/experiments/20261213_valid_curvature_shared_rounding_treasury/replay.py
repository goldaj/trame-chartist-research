from pathlib import Path
import xml.etree.ElementTree as ET
from datetime import datetime,timezone
from decimal import Decimal
import sys,hashlib,json
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
D=86400
NS='http://schemas.microsoft.com/ado/2007/08/dataservices'
def sha(p,x):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==x
def data(path,prefix):
    grid={}
    for q in ET.parse(path).getroot().iter():
        if not q.tag.endswith("}properties"):continue
        txt=q.findtext("{"+NS+"}NEW_DATE");assert txt
        day=int(datetime.fromisoformat(txt[:10]+'T00:00:00+00:00').timestamp())
        assert B(2021)<=day<B(2022)
        if day>=B(2021,12):continue
        vals=[q.findtext("{"+NS+"}"+prefix+f"_{m}YEAR") for m in (5,7,10,20,30)]
        if any(not x for x in vals):continue
        z=[100*Decimal(x) for x in vals];assert all(x==int(x) for x in z)
        assert day not in grid
        grid[day]=np.array(z,dtype=int)
    return grid

from collections import Counter
SIG=((-1,-1),(-1,1),(1,-1),(1,1))
def eval_vec(q):
    a,b,c,d,e=map(int,q);C1=5*c-4*a-e;C2=13*c-10*b-3*d
    naive=set();valid=set()
    for s,v in SIG:
        k=('+' if s>0 else '-')+('+' if v>0 else '-')
        if s*C1+10>0 and v*C2+26>0:naive.add(k)
        k1=-(C1+5*s)*13;k2=-(C2+13*v)*5
        lo=max(-65,k1 if s>0 else -1000000,k2 if v>0 else -1000000)
        hi=min(65,k1 if s<0 else 1000000,k2 if v<0 else 1000000)
        if lo<hi:valid.add(k)
    assert valid<=naive and valid
    return naive,valid
A,Bn=eval_vec([-2,-3,-2,-3,3]);assert "+-" in A and "+-" not in Bn
def main(real,nom):
    sha(real,"ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
    sha(nom,"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef")
    R,N=data(real,"TC"),data(nom,"BC");common=sorted(R.keys()&N.keys())
    assert len(common)<=229
    sources={"real":R,"nominal":N};C={k:Counter() for k in sources};typ={k:Counter() for k in sources};bad_dates=set();snap=0
    for a,b in zip(common,common[1:]):
        if b-a>4*D:continue
        obs=b+2*D;assert b+D+6*3600<=obs<b+2*D+3600
        snap+=1
        for key,z in sources.items():
            raw,feasible=eval_vec(z[b]-z[a])
            C[key]["raw"]+=len(raw);C[key]["jointly_possible"]+=len(feasible)
            C[key]["unique"]+=int(len(feasible)==1)
            C[key]["excluded_dates"]+=int(raw!=feasible)
            if raw!=feasible:bad_dates.add(obs)
            for k in raw-feasible:typ[key][k]+=1
    print(json.dumps(dict(source_lengths=[len(R),len(N)],common=len(common),variations=snap,dates_union=len(bad_dates),counts=C,excluded_types=typ),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
