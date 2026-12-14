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
def main(manifest,cache):
    raw=Path(manifest).read_bytes()
    assert sha(raw)=="62e47123d47232bb88aad34139c9b0d0a078059ba130d76561bd6ab39a01cd25"
    entries=json.loads(raw);assert len(entries)==339
    moments=set()
    for perm in set(permutations((13,-10,-6,9))):
        b,lo,hi,p,r=age([(1,15),(2,8),*((3,v) for v in perm)],1)
        moments.add(p)
    assert min(moments)==lo and max(moments)==hi and lo<hi
    out={res:Counter() for res in (1,100,1000)};rows=0;n=0;years=Counter()
    for k,item in entries.items():
        if not item.get("valid") or item.get("state")!="checked":continue
        f=Path(cache)/(k+".json")
        if not f.is_file():continue
        d=f.read_bytes();assert sha(d)==item["sha256"]
        raw=json.loads(d,parse_float=Decimal)
        rows+=len(raw);n+=1;years[k[:4]]+=1
        e=int(datetime.strptime(k,"%Y%m%dT%H").replace(tzinfo=timezone.utc).timestamp()*1000)
        s=e-17*60000
        assert all(s<=row[1]<s+12*60000 for row in raw)
        precision=max(0,max(-Decimal(x[2]).as_tuple().exponent for x in raw))
        data=[(t-s,int(Decimal(v).scaleb(precision))) for _,t,v,_ in raw]
        assert all(Decimal(v).scaleb(-precision)==x[2] for (_,v),x in zip(data,raw))
        for res,c in out.items():
            b,lo,hi,p,r=age(data,res);c["window"]+=1
            if b==0:c["zero_net"]+=1;continue
            c["exact_date_mean"]+=lo==hi
            c["reverse_differs"]+=p!=r
            mid=6*60000*abs(b)
            c["strict_before_mid"]+=hi<mid
            c["strict_after_mid"]+=lo>mid
            c["exact_mid"]+=lo==hi==mid
            c["ambiguous_mid"]+=lo<=mid<=hi and lo!=hi
            c["largest_span_ms"]=max(c["largest_span_ms"],(hi-lo+abs(b)-1)//abs(b))
    assert n==238
    print(json.dumps(dict(n=n,rows=rows,years=years,resolutions=out,weighted_fixture_moments=sorted(moments)),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
