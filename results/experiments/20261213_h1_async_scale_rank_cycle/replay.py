from collections import Counter
import csv,gzip,hashlib,json,sys
from fractions import Fraction
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
import numpy as np
B=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
E=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
H=3600
def verify(f,d):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==d

from statistics import median
def read_market(path):
    verify(path,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
    tape={};a=[];hour=None;prev=0
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B<=t<E and t%60==0 and t>prev;prev=t
            if t//H!=hour:hour=t//H;a=[]
            a.append((t,Decimal(x["open"]),Decimal(x["close"]),Decimal(x["volume"])))
            if t%H==3540 and len(a)==60 and a[0][0]==t-3540:
                vals=[]
                for l in (5,15,60):
                    z=a[-l:];op,cl=z[0][1],z[-1][2]
                    if op<=0 or sum(j[3] for j in z)<=0:break
                    vals.append(Fraction(cl-op)/Fraction(op))
                if len(vals)==3:tape[t+60]=vals
    market={}
    for t,xx in tape.items():
        prev=[tape.get(t-j*H) for j in range(1,25)]
        if any(v is None for v in prev):continue
        scales=[median(abs(v[j]) for v in prev) for j in range(3)]
        if min(scales)<=0:continue
        seq=[]
        for x,s in zip(xx,scales):
            a=abs(x)/s
            seq.append(a)
        market[t]=seq
    return market

def first(x,order):
    z=[0,0,0];cycles=[]
    for i,r in enumerate(x):
        j=order[i%3]; k=(j+1)%3
        z[j]=int(r[j]>r[k])-int(r[j]<r[k])
        cy=z[0] if z[0] and z[0]==z[1]==z[2] else 0
        cycles.append(cy)
    pp=next((i+1 for i,c in enumerate(cycles) if c),0)
    return pp,bool(pp and pp<len(x) and cycles[pp])
def main(feed,ref):
    assert first([(3,2,1),(1,3,2),(2,1,3)],(0,1,2))[0]==3
    vals=read_market(feed)
    verify(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with np.load(ref,allow_pickle=False) as g:
        k=(g["t"]>=B)&(g["t"]<E)
        h,Y,p,b=(g[q][k] for q in ("t","y","prior","cut"))
    w=.5/np.bincount(Y.astype(int))[Y.astype(int)]; wrong=(b>p)!=(Y==1); base=float(w[~wrong].sum())
    a=Counter(); arms=[np.zeros(len(h),bool) for _ in range(3)]
    for i,t in enumerate(h):
        x=[vals.get(t-j*H) for j in (5,4,3,2,1)]
        if any(s is None for s in x):a["missing"]+=1;continue
        if any(len(set(s))<3 for s in x):a["ties"]+=1;continue
        assert all(not (q[0]>q[1]>q[2]>q[0] or q[0]<q[1]<q[2]<q[0]) for q in x)
        a["common"]+=1
        u,r=first(x,(0,1,2));v,s=first(x,(0,2,1))
        a["cut_012"]+=int(bool(u));a["cut_021"]+=int(bool(v))
        a["both_close"]+=int(bool(u and v));a["both_same_step"]+=int(bool(u and u==v))
        a["date_changes"]+=int(u!=v)
        a["followup_012"]+=int(0<u<5);a["persists_012"]+=int(r)
        a["followup_021"]+=int(0<v<5);a["persists_021"]+=int(s)
        arms[0][i]=bool(u);arms[1][i]=bool(v);arms[2][i]=bool(u and v)
    detail={}
    for key,m in zip(("012","021","stable_to_schedule"),arms):
        e=m&wrong
        detail[key]={"err":int(e.sum()),"perfect":float(base+w[e].sum())}
    print(json.dumps(dict(n=len(h),base=base,origins=a,arms=detail),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
