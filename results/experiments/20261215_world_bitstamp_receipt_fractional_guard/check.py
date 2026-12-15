import csv,gzip,sys,json
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
DAY=sys.argv[1]
assert DAY in ("2020-04-01","2021-11-01","fixture")
D=int(datetime.fromisoformat("2020-04-01" if DAY=="fixture" else DAY).replace(tzinfo=timezone.utc).timestamp())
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
        M["last_second"]=M.get("last_second",0)+sum(r[0]>=D*S+(k+1)*H-S for r in G)
        M["last_100ms"]=M.get("last_100ms",0)+sum(r[0]>=D*S+(k+1)*H-100_000 for r in G)
        for delay in (0,100,250,1000):
            item=M["by_delay"].setdefault(str(delay),dict(late_trades=0,hours_with_lates=0,close_stable=0,
                all_ohlc_stable=0,ohlcv_stable=0,reference_reconciled_close_stable=0,reference_reconciled_ohlcv_stable=0))
            bound=D*S+(k+1)*H+delay*1000
            known=[r for r in G if r[1]<=bound]; p=calc(known)
            late=len(G)-len(known)
            item["late_trades"]+=late;item["hours_with_lates"]+=int(late>0)
            item["close_stable"]+=int(p is not None and p[-2]==f[-2])
            item["all_ohlc_stable"]+=int(p is not None and p[:4]==f[:4])
            item["ohlcv_stable"]+=int(p is not None and p==f)
            if same:item["reference_reconciled_close_stable"]+=int(p is not None and p[-2]==q[-2])
            if both and f==q:item["reference_reconciled_ohlcv_stable"]+=int(p is not None and p==q)
    print(json.dumps(M,indent=2))
if __name__=="__main__":
    a=(1,1,0,"a",Decimal("42"),Decimal("1"))
    b=(2,101_000,1,"b",Decimal("42"),Decimal("2"))
    known=[r for r in (a,b) if r[1]<=100_000]
    assert calc(known)[:4]==calc((a,b))[:4] and calc(known)[4]!=calc((a,b))[4]
    assert calc([r for r in (a,b) if r[1]<=250_000])==calc((a,b))
    if DAY=="fixture": print("fixture OK")
    else: main(*sys.argv[2:])
