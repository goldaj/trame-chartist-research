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
out={}
for m0,d0,m1 in [(11,30,12),(12,31,1)]:
    month=f"2019-{m0}"
    to_ms=lambda t:int(t.timestamp()*1000)
    start=to_ms(datetime(2019,m0,1,tzinfo=timezone.utc))
    end=to_ms(datetime(2020 if m1==1 else 2019,m1,1,tzinfo=timezone.utc))
    path=Path(sys.argv[1])/f"BTCUSDT-1m-{month}.zip"
    sha=hashlib.sha256(path.read_bytes()).hexdigest()
    assert sha==path.with_suffix(".zip.CHECKSUM").read_text().split()[0]
    B={}; last=-1
    with zipfile.ZipFile(path) as z, z.open(path.with_suffix(".csv").name) as stream:
        for x in csv.reader(io.TextIOWrapper(stream)):
            t=int(x[0]); end_ms=int(x[6])
            assert start<=t<end and t%60000==0 and t>last and end_ms-t==59999
            o,h,l,c,v=map(Decimal,x[1:6])
            assert all(a.is_finite() for a in (o,h,l,c,v)) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
            B[t]=(o,h,l);last=t
    co={b:{k:Counter() for k in (60,30,5,1)} for b in (20,40)}
    num=0
    for t in range(start,end,3600000):
        times=range(t,t+3600000,60000)
        if not all(j in B for j in times):continue
        X=[B[j] for j in times]; num+=1
        for b,C in co.items():
            f=Decimal(b)/10000;lo=X[0][0]*(1-f);hi=X[0][0]*(1+f)
            prev="?"
            for k,T in C.items():
                cur=token(groups(X,k),lo,hi);T[cur]+=1
                assert prev=="?" or prev==cur
                prev=cur
    assert (end-start)//3600000==d0*24
    out[month]={"archive_sha":sha,"rows":len(B),"hours_possible":d0*24,"complete_hours":num,"counts":co}
print(json.dumps(out,indent=2))
