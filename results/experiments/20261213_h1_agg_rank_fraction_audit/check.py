import csv,hashlib,io,json,sys,zipfile
from collections import Counter
from pathlib import Path
STATIC="7019d8ed5ed068b34b02045134d09377f99f8ec9a4b9200cdc264f7ab867b32a"

def parse(path,hash_):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==hash_
    with zipfile.ZipFile(path) as z, z.open(z.namelist()[0]) as f:
        yield from csv.reader(io.TextIOWrapper(f))

def qint(q):
    assert len(q.split(".")[1])==8
    return int(q.replace(".",""))

def compare(raw, agg):
    out=[Counter() for _ in range(3)]
    groups=Counter()
    next_id=None
    for _,px,q,a,b,ms,s,_ in agg:
        a,b,ms=map(int,(a,b,ms))
        assert a<=b and (next_id is None or next_id==a)
        Q=qint(q)
        n=b-a+1
        thresholds=[(Q*z+3)//4 for z in (1,2,3)]
        found=[None]*3
        total=0
        for seq in range(a,b+1):
            rid,rpx,rq,_,rms,rs,_=next(raw)
            assert int(rid)==seq and rpx==px and int(rms)==ms and rs==s
            total+=qint(rq)
            i=seq-a+1
            if n>1:
                for j,k in enumerate(thresholds):
                    if found[j] is None and total>=k:found[j]=(i,total-k)
        assert Q==total
        next_id=b+1
        groups["all"]+=1
        if n==1:continue
        groups["multi"]+=1
        for j,(k,(i,e)) in enumerate(zip(thresholds,found)):
            lo=max(1,k-Q+n)
            hi=min(n,k)
            assert lo<=i<=hi and 0<=e<=Q-(n-i)-k
            assert i!=n or e==Q-k
            naive=(n*k+Q-1)//Q
            out[j]["rank_fixed"]+=lo==hi
            out[j]["rank_first"]+=i==1
            out[j]["rank_last"]+=i==n
            out[j]["uniform_exact"]+=i==naive
            out[j]["uniform_abs_error"]+=abs(i-naive)
            out[j]["width"]+=hi-lo
            out[j]["observed_overrun_zero"]+=e==0
    assert next(raw,None) is None and groups["multi"]>0
    return dict(groups=groups,thresholds=out)

f1=[["1","1","0.00000001","","60000","True",""],["2","1","0.00000002","","60000","True",""]]
f2=[["x","1","0.00000003","1","2","60000","True",""]]
assert compare(iter(f1),iter(f2))["thresholds"][0]["rank_fixed"]==1
if __name__=="__main__":
    raw,agg=map(Path,sys.argv[1:3])
    hash_,filename=Path(str(raw)+".CHECKSUM").read_text().split()
    assert filename==raw.name and hash_=="730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145"
    print(json.dumps(compare(parse(raw,hash_),parse(agg,STATIC)),sort_keys=True))
