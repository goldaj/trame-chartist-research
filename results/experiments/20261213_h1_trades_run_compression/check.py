import csv,hashlib,io,json,sys,zipfile
from collections import Counter
from pathlib import Path
KEY="730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145"

def summarize(rows):
    a=Counter(); b=Counter(); previous=None
    def flush(key,n,q):
        ms,_,side=key
        minute=ms//60000
        b[minute,side,"volume"]+=q
        b[minute,side,"trades"]+=n
        b[minute,side,"packets"]+=1
    n=q=0
    for ms,price,side,qty in rows:
        key=ms,price,side
        minute=ms//60000
        a[minute,side,"volume"]+=qty
        a[minute,side,"trades"]+=1
        if key!=previous and previous is not None:
            flush(previous,n,q)
            n=q=0
        n+=1
        q+=qty
        previous=key
    if n: flush(previous,n,q)
    assert a==Counter({k:v for k,v in b.items() if k[2]!="packets"})
    minutes={k[0] for k in a}
    return dict(minutes=len(minutes),trades=sum(v for k,v in a.items() if k[2]=="trades"),packets=sum(v for k,v in b.items() if k[2]=="packets"),minutes_different_counts=sum(sum(b[m,s,"packets"] for s in ("True","False"))!=sum(a[m,s,"trades"] for s in ("True","False")) for m in minutes), minute_side_rows=sum(k[2]=="trades" for k in a))

def parse(r):
    prev=None
    for trade_id,px,q,_,ms,s,_ in r:
        ms,trade_id=int(ms),int(trade_id)
        assert s in ("True","False") and len(q.split(".")[1])==8
        if prev is not None:
            assert ms>=prev[0] and trade_id==prev[1]+1
        prev=ms,trade_id
        yield ms,px,s,int(q.replace(".",""))

assert summarize([(0,"9","True",1),(0,"9","True",2),(0,"9","False",3),(0,"9","True",4),(1,"9","True",5)])["packets"]==4
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()==KEY
with zipfile.ZipFile(p) as z, z.open(z.namelist()[0]) as f:
    print(json.dumps(summarize(parse(csv.reader(io.TextIOWrapper(f)))),sort_keys=True))
