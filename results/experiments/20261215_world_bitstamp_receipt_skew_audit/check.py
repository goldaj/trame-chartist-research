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
def calc(rows):
    if not rows:return None
    r=sorted(rows,key=lambda x:(x[0],x[2]))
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
    rows=list(read(raw)); blocks=defaultdict(list)
    for r in rows:
        k=(r[0]-D*S)//H
        if 0<=k<23:blocks[k].append(r)
    expected={'2019-07-01':'ddd7613128ca63adf4a35d15e9390679b4b713592913ca9083253c140351f990','2020-03-01':'a4ec1a2a64aa2bb74d2eca05c1d16a0ff4894cd0ace21c7bdd7ec2614765248a','2021-05-01':'176c25d77c10243770e3254df2e6b7a28fc8949fe55fe3697ed0a7a3f07e1b43'}
    assert sha256(Path(raw).read_bytes()).hexdigest()==expected[DAY]
    closes=refs(ref)
    ids=[r[3] for r in rows if r[3]]
    M=dict(file_sha256=sha256(Path(raw).read_bytes()).hexdigest(),rows=len(rows),duplicate_ids=len(ids)-len(set(ids)),
        no_id=len(rows)-len(ids),receipt_inversions=sum(b[1]<a[1] for a,b in zip(rows,rows[1:])),
        clock_negative_rows=sum(r[1]<r[0] for r in rows),n_hours=23,reference_covered=0,all_price_matches=0,
        all_exact_matches=0,volume_tolerance_matches=0,fields={},by_delay={})
    for k in range(23):
        G=blocks[k]; f=calc(G); q=closes.get(k)
        both=f is not None and q is not None
        M["reference_covered"]+=int(both)
        same=both and f[:4]==q[:4]
        M["all_price_matches"]+=int(same)
        M["all_exact_matches"]+=int(both and f==q)
        if both:
            M["volume_tolerance_matches"]+=int(abs(f[4]-q[4])<=Decimal("0.00000001"))
            for j,name in enumerate(names):M["fields"][name]=M["fields"].get(name,0)+int(f[j]==q[j])
        for delay in (0,1,5):
            item=M["by_delay"].setdefault(str(delay),dict(late_trades=0,hours_with_lates=0,close_stable=0,
                all_ohlc_stable=0,ohlcv_stable=0,reference_reconciled_close_stable=0,reference_reconciled_ohlcv_stable=0))
            bound=D*S+(k+1)*H+delay*S
            known=[r for r in G if r[1]<=bound]; p=calc(known)
            late=len(G)-len(known)
            item["late_trades"]+=late;item["hours_with_lates"]+=int(late>0)
            item["close_stable"]+=int(p is not None and p[-2]==f[-2])
            item["all_ohlc_stable"]+=int(p is not None and p[:4]==f[:4])
            item["ohlcv_stable"]+=int(p is not None and p==f)
            if same:item["reference_reconciled_close_stable"]+=int(p is not None and p[-2]==q[-2])
            if both and f==q:item["reference_reconciled_ohlcv_stable"]+=int(p is not None and p==q)
    a0=[r[1]-r[0] for k in blocks for r in blocks[k]]
    from statistics import quantiles,median
    edges=[D*S+(j+1)*H-r[0] for j in blocks for r in blocks[j]]
    items=quantiles(a0,n=100,method='inclusive')
    M['clock_delta_ms']=dict(n=len(a0),p50=median(a0)/1000,p95=items[94]/1000,p99=items[98]/1000,max=max(a0)/1000)
    M['boundary']=dict(last_100ms=sum(x<=100000 for x in edges),last_second=sum(x<=1000000 for x in edges))
    print(json.dumps(M,indent=2))
if __name__=="__main__":main(*sys.argv[2:])
