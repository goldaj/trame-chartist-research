from collections import Counter
from decimal import Decimal
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,sys,zipfile

def token(bs, lo, hi):
    for o,h,l in bs:
        if o>=hi:return "U"
        if o<=lo:return "D"
        up=h>=hi; down=l<=lo
        if up and down:return "?"
        if up:return "U"
        if down:return "D"
    return "N"
fixtures=[([(5,6,4)],"N"), ([(5,10,5)],"U"), ([(5,6,0)],"D"), ([(5,10,0)],"?"), ([(10,11,0)],"U"), ([(0,11,0)],"D")]
for x,v in fixtures:assert token(x,0,10)==v
def groups(q,k):
    return [(x[0][0],max(a[1] for a in x),min(a[2] for a in x))
            for x in (q[i:i+k] for i in range(0,len(q),k))]
def crawl(X,lo,hi):
    reads={k:0 for k in (60,30,5,1)}
    next_size={60:30,30:5,5:1}
    def inside(U):
        n=len(U);reads[n]+=1
        z=token(groups(U,n),lo,hi)
        if z!="?" or n==1:return z
        k=next_size[n]
        for j in range(0,n,k):
            w=inside(U[j:j+k])
            if w!="N":return w
        raise AssertionError("ambiguous parent must hit in some child")
    return inside(X),reads
for w,expect in fixtures:
    V=w*60
    assert crawl(V,0,10)[0]==token(V,0,10)==expect
def measure(hours):
    kmins=(60,30,5,1);out={"hours":len(hours),"ambiguous_fixed5":0,"ambiguous_minute":0,"triggered_minute":0,
          "counts_read":{k:0 for k in kmins},"sum_fixed5_earlystop":0,"sum_minute_earlystop":0,"max_total_read":0,
          "minute_disagreement":0}
    def count_until(B,lo,hi):
        for j,v in enumerate(B,1):
            if token([v],lo,hi)!="N":return j
        return len(B)
    for X in hours:
        o=X[0][0]; lo=o*Decimal(".998");hi=o*Decimal("1.002")
        got,c=crawl(X,lo,hi)
        true=token(X,lo,hi)
        if got!=true:out["minute_disagreement"]+=1
        five=groups(X,5)
        out["ambiguous_fixed5"]+=int(token(five,lo,hi)=="?")
        out["ambiguous_minute"]+=int(true=="?")
        out["triggered_minute"]+=int(c[1]>0)
        out["sum_fixed5_earlystop"]+=count_until(five,lo,hi)
        out["sum_minute_earlystop"]+=count_until(X,lo,hi)
        out["max_total_read"]=max(out["max_total_read"],sum(c.values()))
        for k in kmins:out["counts_read"][k]+=c[k]
    assert out["minute_disagreement"]==0
    return out
out={}
for m0,d0,m1 in [(11,30,12),(12,31,1)]:
    month=f"2019-{m0}"
    to_ms=lambda t:int(t.timestamp()*1000)
    start=to_ms(datetime(2019,m0,1,tzinfo=timezone.utc)); end=to_ms(datetime(2020 if m1==1 else 2019,m1,1,tzinfo=timezone.utc))
    p=Path(sys.argv[1])/f"BTCUSDT-1m-{month}.zip";sha=hashlib.sha256(p.read_bytes()).hexdigest()
    assert sha==p.with_suffix(".zip.CHECKSUM").read_text().split()[0]
    B={};last=-1
    with zipfile.ZipFile(p) as z,z.open(p.with_suffix(".csv").name) as stream:
        for x in csv.reader(io.TextIOWrapper(stream)):
            t=int(x[0]);assert start<=t<end and t%60000==0 and t>last and int(x[6])-t==59999
            o,h,l,c,v=map(Decimal,x[1:6])
            assert all(a.is_finite() for a in (o,h,l,c,v)) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
            B[t]=(o,h,l);last=t
    V=[]
    for t in range(start,end,3600000):
        times=range(t,t+3600000,60000)
        if all(j in B for j in times):V.append([B[j] for j in times])
    out[month]={"source_hash":sha,**measure(V)}
B={};dig={}
for tag,expected in [("am","c8d63988727e186e3ecc417fc9fc773e4a6c25bdb1f0ed6f7cfdd2030d565c62"),("pm","851b9ca5224e61fd932d3e86fe5fa5158397eba818b3a6f91a555f052b15949c")]:
    p=Path(sys.argv[2])/(tag+".json"); raw=p.read_bytes();dig[tag]=hashlib.sha256(raw).hexdigest();assert dig[tag]==expected
    d=json.loads(raw)["data"];assert d["pair"]=="BTC/USD"
    for r in d["ohlc"]:
        t=int(r["timestamp"]);assert t not in B
        B[t]=tuple(Decimal(r[k]) for k in ("open","high","low"))
head=int(datetime(2018,10,1,tzinfo=timezone.utc).timestamp())
assert sorted(B)==list(range(head,head+86400,60))
out["2018-10-01"]={"source_hashes":dig,**measure([[B[t] for t in range(s,s+3600,60)] for s in range(head,head+86400,3600)])}
assert out["2019-11"]["hours"]+out["2019-12"]["hours"]==1458 and out["2018-10-01"]["hours"]==24
print(json.dumps(out,indent=2))
