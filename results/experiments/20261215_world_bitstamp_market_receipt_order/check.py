import csv,gzip,sys,json
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
DAY=sys.argv[1]
assert DAY in ("2019-07-01","2020-03-01","2021-05-01")
D=int(datetime.fromisoformat(DAY).replace(tzinfo=timezone.utc).timestamp())
S=1_000_000; H=3600*S
names=["open","high","low","close","volume"]
def read(f):
    with gzip.open(f,"rt",newline="") as stream:
        r=csv.DictReader(stream)
        assert {"timestamp","local_timestamp","price","amount","id"}<=set(r.fieldnames)
        for i,k in enumerate(r):
            t=int(k["timestamp"]);a=int(k["local_timestamp"])
            assert D*S<=a<(D+86400)*S
            yield t,a,i,k["id"],Decimal(k["price"]),Decimal(k["amount"])
def calc(rows,clock=0):
    if not rows:return None
    r=sorted(rows,key=lambda x:(x[clock],x[2]))
    p=[x[4] for x in r]
    return p[0],max(p),min(p),p[-1],sum(x[5] for x in r)
def refs(f):
    result={}
    with gzip.open(f,"rt",newline="") as s:
        for r in csv.DictReader(s):
            stamp=r["datetime_utc"]
            if stamp[:10]<DAY:continue
            if stamp[:10]>DAY:break
            t=int(datetime.fromisoformat(stamp).timestamp())
            assert t%3600==0
            result[(t-D)//3600]=tuple(Decimal(r[k]) for k in names)
    return result
def main(raw,ref):
    a=(1,3,0,"a",Decimal("10"),Decimal("1"))
    b=(2,2,1,"b",Decimal("20"),Decimal("1"))
    x,y=calc([a,b]),calc([a,b],1)
    assert x[1:3]==y[1:3] and x[4]==y[4] and x[3]>x[0] and y[3]<y[0]
    expected={'2019-07-01':'ddd7613128ca63adf4a35d15e9390679b4b713592913ca9083253c140351f990','2020-03-01':'a4ec1a2a64aa2bb74d2eca05c1d16a0ff4894cd0ace21c7bdd7ec2614765248a','2021-05-01':'176c25d77c10243770e3254df2e6b7a28fc8949fe55fe3697ed0a7a3f07e1b43'}
    assert sha256(Path(raw).read_bytes()).hexdigest()==expected[DAY]
    W=defaultdict(list)
    for r in read(raw):
        k=(r[0]-D*S)//H
        if 0<=k<23 and r[1]<=D*S+(k+1)*H: W[k].append(r)
    q=refs(ref); out=Counter()
    for k in range(23):
        G=W[k]
        if not G: continue
        out["windows"]+=1
        g=sorted(G,key=lambda x:(x[1],x[2]))
        iv=sum(a[0]>b[0] for a,b in zip(g,g[1:]))
        out["adjacent_inversions"]+=iv
        out["windows_with_inversion"]+=bool(iv)
        out["trades"]+=len(g)
        x,y=calc(G),calc(G,1)
        for j,key in enumerate(names): out["changed_"+key]+=x[j]!=y[j]
        def sign(a): return (a[3]>a[0])-(a[3]<a[0])
        out["changed_sign"]+=sign(x)!=sign(y)
        for i,j in [(0,"open"),(-1,"close")]:
            z=sorted(G,key=lambda a:a[0])[i][0]
            out["tied_different_"+j]+=len({r[4] for r in G if r[0]==z})>1
        out["market_matches_ref_ohlc"]+=k in q and x[:4]==q[k][:4]
        out["receipt_matches_ref_ohlc"]+=k in q and y[:4]==q[k][:4]
    print(json.dumps(dict(date=DAY,**out),indent=2))
if __name__=="__main__":main(*sys.argv[2:])
