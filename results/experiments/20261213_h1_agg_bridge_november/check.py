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
    out=Counter()
    next_id=None
    for _,px,q,a,b,ms,s,_ in agg:
        a,b,ms=map(int,(a,b,ms))
        assert a<=b and (next_id is None or next_id==a)
        lo=hi=None
        n=amount=0
        for seq in range(a,b+1):
            rid,rpx,rq,_,rms,rs,_=next(raw)
            assert int(rid)==seq
            out["side_mismatch"]+=rs!=s
            out["price_mismatch"]+=rpx!=px
            rms=int(rms)
            lo=rms if lo is None else min(lo,rms)
            hi=rms if hi is None else max(hi,rms)
            n+=1
            amount+=qint(rq)
        out["volume_mismatch"]+=amount!=qint(q)
        out["groups"]+=1
        out["trades"]+=n
        out["multi_trade"]+=n>1
        out["multi_ms"]+=hi>lo
        out["match_first"]+=ms==lo
        out["match_last"]+=ms==hi
        out["outside"]+=not lo<=ms<=hi
        out["cross_minute"]+=lo//60000!=hi//60000
        out["cross_hour"]+=lo//3600000!=hi//3600000
        out["max_span_ms"]=max(hi-lo,out["max_span_ms"])
        next_id=b+1
    assert next(raw,None) is None and out["trades"]>0
    return out

f1=[["1","1","0.00000001","","59999","True",""],["2","1","0.00000002","","60000","True",""]]
f2=[["x","1","0.00000003","1","2","60000","True",""]]
assert compare(iter(f1),iter(f2))["cross_minute"]==1
assert compare(iter(f1),iter(f2))["volume_mismatch"]==0
if __name__=="__main__":
    raw,agg=map(Path,sys.argv[1:3])
    hash_,filename=Path(str(raw)+".CHECKSUM").read_text().split()
    assert filename==raw.name and hash_=="730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145"
    print(json.dumps(compare(parse(raw,hash_),parse(agg,STATIC)),sort_keys=True))
