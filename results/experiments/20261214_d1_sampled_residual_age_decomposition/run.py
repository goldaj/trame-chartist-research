import sys,json,hashlib
from itertools import groupby,permutations
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()
def trim(A,old,keep):
    assert old>=keep>=0
    removed=old-keep
    while removed:
        t,v=A[-1]
        if v>removed:A[-1]=(t,v-removed);break
        A.pop();removed-=v
def step(A,Z,b,B,S,t):
    new=b+B-S
    if b*new<=0:
        A.clear();Z.clear()
        if new:A.append((t,abs(new)));Z.append((t,abs(new)))
    else:
        opp=S if b>0 else B
        for seq,keep in ((A,min(abs(b),abs(new))),(Z,max(0,abs(b)-opp))):
            trim(seq,abs(b),keep)
            if abs(new)>keep:seq.append((t,abs(new)-keep))
    return new
def slow(state,b,t,v):
    if b*v>=0:state.append((t,abs(v)))
    elif abs(v)<=abs(b):trim(state,abs(b),abs(b)-abs(v))
    else:state[:]=[(t,abs(v)-abs(b))]
    return b+v
def moment(A):return sum(t*v for t,v in A)
def age(data,res):
    b=bp=br=0;A=[];Z=[];P=[];R=[]
    for t,g in groupby(data,key=lambda x:(x[0]//res+1)*res-1):
        vv=[v for ts,v in g]
        b=step(A,Z,b,sum(v for v in vv if v>0),-sum(v for v in vv if v<0),t)
        for v in vv:bp=slow(P,bp,t,v)
        for v in vv[::-1]:br=slow(R,br,t,v)
    lo,hi,p,r=map(moment,(A,Z,P,R))
    assert b==bp==br and lo<=p<=hi and lo<=r<=hi
    assert all(sum(v for _,v in X)==abs(b) for X in (A,Z,P,R))
    return b,lo,hi,p,r
from fractions import Fraction
from collections import defaultdict

def components(raws):
    s=max(0,max(-Decimal(x[2]).as_tuple().exponent for A in raws for x in A))
    factor=10**s;day0=raws[0][0][1]//86400000*86400000
    converted=[]
    for j,A in enumerate(raws):
        v=[]
        for _,t,q,_ in A:
            m=int(Decimal(q)*factor);assert Decimal(m)/factor==q
            v.append((t-day0,m,j))
        converted+=v
    b=0;A=[];Z=[]
    windows={}
    for t,g in groupby(converted,key=lambda w:w[0]):
        g=list(g);j=g[0][2]
        assert all(w[2]==j for w in g);assert t not in windows
        windows[t]=j
        b=step(A,Z,b,sum(v for _,v,_ in g if v>0),-sum(v for _,v,_ in g if v<0),t)
    if not b:return None
    own=[(t,abs(m),j) for t,m,j in converted if b*m>0]
    net=abs(b)
    mu=Fraction(sum(t*m for t,m,j in own),sum(m for t,m,j in own))
    eta={j:Fraction(sum(t*m for t,m,k in own if k==j),sum(m for t,m,k in own if k==j)) for j in range(4) if any(k==j for t,m,k in own)}
    def split(S):
        masses=Counter()
        for t,m in S:masses[windows[t]]+=m
        assert sum(masses.values())==net
        ti=moment(S)
        within=ti-sum(m*eta[j] for j,m in masses.items())
        between=sum(m*(eta[j]-mu) for j,m in masses.items())
        assert ti-net*mu==within+between
        return ti-net*mu,within,between,len(masses)
    return split(A),split(Z)

def sg(x):return (x>0)-(x<0)
def main(manifest,cache):
    raw=Path(manifest).read_bytes();assert sha(raw)=="62e47123d47232bb88aad34139c9b0d0a078059ba130d76561bd6ab39a01cd25"
    entries=json.loads(raw);assert len(entries)==339
    dates=defaultdict(dict)
    for k,item in entries.items():
        f=Path(cache)/(k+".json")
        if not item.get("valid") or item.get("state")!="checked" or not f.is_file():continue
        d=f.read_bytes();assert sha(d)==item["sha256"]
        raw=json.loads(d,parse_float=Decimal)
        e=int(datetime.strptime(k,"%Y%m%dT%H").replace(tzinfo=timezone.utc).timestamp()*1000)
        s=e-17*60000
        assert all(s<=row[1]<s+12*60000 for row in raw)
        assert s//86400000==e//86400000 and e+3600000<(s//86400000+1)*86400000
        dates[k[:8]][k[-2:]]=raw
    subsets={d:w for d,w in dates.items() if set(w)=={"01","07","13","19"}}
    out=Counter();years=Counter()
    for d,groups in subsets.items():
        out["four_windows"]+=1; years[d[:4]]+=1
        z=components([groups[k] for k in ("01","07","13","19")])
        if z is None:out["zero_net"]+=1;continue
        for suff,(full,within,between,support) in zip(("old","new"),z):
            out["within_vs_total_opposite_"+suff]+=sg(full)*sg(within)==-1
            out["between_dominates_"+suff]+=abs(between)>abs(within)
            out["one_surviving_packet_"+suff]+=support==1
        out["total_certified_nonzero"]+=sg(z[0][0])==sg(z[1][0])!=0
        out["within_agree_at_extremes"]+=sg(z[0][1])==sg(z[1][1])!=0
        out["both_endpoints_opposite_total"]+=all(sg(f)*sg(w)==-1 for f,w,b,n in z)
    print(json.dumps(dict(metrics=out,years=years,dates_available=len(dates)),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
