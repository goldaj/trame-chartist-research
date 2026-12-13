import re,sys,json,hashlib,statistics
from pathlib import Path
from datetime import datetime
from collections import defaultdict,Counter
from decimal import Decimal
M=60000000000
def ld(f,sha):
    b=Path(f).read_bytes();assert hashlib.sha256(b).hexdigest()==sha
    return b.decode()
def stamp(x):
    m=re.fullmatch(r'(.*)\.(\d{1,9})Z',x)
    return int(datetime.fromisoformat(m[1]+'+00:00').timestamp())*10**9+int(m[2].ljust(9,'0'))
def s(x):return (x>0)-(x<0)
def hit(V,h):
    b=0
    for t,i,q in V:
        b+=q
        if abs(b)>=h:return t,s(b)
    return None
assert hit([(0,0,Decimal('.075'))],Decimal('.1')) is None
assert hit([(0,0,Decimal('.075')),(1,1,Decimal('.075'))],Decimal('.1'))==(1,1)
def parse(a,b):
    A=json.loads(ld(a,'185755df63afdbd0e7ec338f5f013a3134c1e9dc0813b157344ed1ce4dd8e41e'),parse_float=Decimal)
    F=ld(b,'5d2873674d4288024c00c8560e351a66f45a9134d4d94b069b8371f2713f48d1')
    start=stamp('2021-07-01T00:43:00.0Z')
    stop=start+10*M
    rest={i:(t,q,p) for i,t,q,p in A if start//10**6<=t<stop//10**6}; W=defaultdict(dict)
    for n,line in enumerate(F.splitlines()):
        if not line:continue
        s,j=line.split(' ',1);x=json.loads(j,parse_float=Decimal);r=stamp(s)
        assert start<=r<stop
        if not (isinstance(x,list) and len(x)>=5 and x[1] in ('te','tu')):continue
        assert x[-2:]==['trades','BTCUSD']
        k=x[1];i,t,q,p=x[2]
        if i not in rest:continue
        assert k not in W[i];W[i][k]=(t,q,p,r,n)
    out={}
    for tag in ('strict','identity'):
        U=[]
        for i,k in W.items():
            if k.keys()!={'te','tu'}:continue
            u,v=k['te'],k['tu']
            if u[:3]!=v[:3]:continue
            t0,q0,p0=rest[i];t,q,p=u[:3]
            if (q,p)!=(q0,p0) or (tag=='strict' and t!=t0) or t-t0 not in (0,-1):continue
            U.append((u[3:],v[3:],q))
        arms=dict(te=[(*u,q) for u,v,q in U],tu=[(*v,q) for u,v,q in U],
            naive=[(*r,q) for u,v,q in U for r in (u,v)],first=[(*min(u,v),q) for u,v,q in U])
        MINS={k:defaultdict(list) for k in arms}
        for k,v in arms.items():
            for e in sorted(v):MINS[k][e[0]//M].append(e)
        thresholds={}
        for h in (Decimal('.1'),Decimal(1)):
            cols={k:[hit(v[m],h) for m in range(start//M,stop//M)] for k,v in MINS.items()}
            primary=cols['first']
            thresholds[str(h)]={}
            for k,L in cols.items():
                dr=[a[0]-b[0] for a,b in zip(L,primary) if a and b and a[1]==b[1]]
                thresholds[str(h)][k]=dict(n_hit=sum(x is not None for x in L),
                    changed_presence=sum(bool(x)!=bool(y) for x,y in zip(L,primary)),
                    sign_flips=sum(bool(x and y and x[1]!=y[1]) for x,y in zip(L,primary)),
                    first_delay_ns=[min(dr),statistics.median(dr),max(dr)] if dr else None)
        out[tag]=dict(n=len(U),double_count_volume_ratio=str(sum(abs(q) for _,_,q in arms['naive'])/sum(abs(q) for _,_,q in arms['first'])),
            confirmation_minute_shifts=sum(u[0]//M!=v[0]//M for u,v,q in U),thresholds=thresholds)
    print(json.dumps(out,indent=2))
if __name__=='__main__':parse(*sys.argv[1:])
