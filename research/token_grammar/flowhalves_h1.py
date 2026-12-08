"""Reconcile minute and hourly BTC taker flow from local spot kline archives."""
from collections import Counter
import csv
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
from io import TextIOWrapper
import json
from pathlib import Path
import zipfile

PROTOCOL="6cf4686579ad91c80183ba8efc9f7ce7a0af950d"
M=60000
H=60*M
def qty(x):
    z=Decimal(x)*100000000
    assert z==z.to_integral_value()
    return int(z)
def sign(x):
    return int(x>0)-int(x<0)
def load(root, freq, year, lo, hi):
    path=root/f"BTCUSDT-{freq}-{year}-11.zip"
    pin,name=path.with_suffix(".zip.CHECKSUM").read_text().split()
    assert sha256(path.read_bytes()).hexdigest()==pin and name.lstrip("*")==path.name
    rows={};width=M if freq=="1m" else H
    with zipfile.ZipFile(path) as z,z.open(path.with_suffix(".csv").name) as stream:
        for c in csv.reader(TextIOWrapper(stream,encoding="ascii")):
            t,e,n=int(c[0]),int(c[6]),int(c[8])
            v,a=qty(c[5]),qty(c[9])
            assert lo<=t<hi and (t-lo)%width==0 and e==t+width-1 and t not in rows
            assert 0<=a<=v and n>=0 and ((v==0)==(n==0))
            rows[t]=(v,a,n,v*sign(Decimal(c[4])-Decimal(c[1])))
    return rows,pin
def totals(m):
    return [sum(c) for c in zip(*m)]
def contrasts(m):
    v0,a0,_,p0=totals(m[:30]);v1,a1,_,p1=totals(m[30:])
    if min(v0,v1)==0:return None
    d=a1*v0-a0*v1
    return (sign(d),sign(2*(a1+a0)-v0-v1),sign(p1*v0-p0*v1))
def check():
    a=[(2,0,1,2)]*30+[(2,2,1,2)]*30
    b=a[30:]+a[:30]
    assert totals(a)==totals(b) and [r[0] for r in a]==[r[0] for r in b]
    assert contrasts(a)==(1,0,0) and contrasts(b)==(-1,0,0)
    assert contrasts([(0,0,0,0)]*30+a[:30]) is None
def run(out):
    check();months={}
    for year in range(2017,2022):
        lo=int(datetime(year,11,1,tzinfo=timezone.utc).timestamp())*1000
        hi=lo+720*H
        m,ms=load(Path("binance_minute_5"),"1m",year,lo,hi)
        h,hs=load(Path("crossvenue02"),"1h",year,lo,hi)
        c=Counter();g=Counter()
        for t in range(lo,hi,H):
            rows=[m.get(s) for s in range(t,t+H,M)]
            if None in rows or t not in h:
                c["incomplete"]+=1;continue
            bad=[k for k,x,y in zip(("volume","taker","trades"),totals(rows)[:3],h[t][:3]) if x!=y]
            if bad:
                c["mismatch_"+"_".join(bad)]+=1;continue
            z=contrasts(rows)
            if z is None:
                c["zero_half"]+=1;continue
            d,p,w=z;rev=contrasts(rows[30:]+rows[:30])
            assert rev==(-d,p,-w)
            c["qualified"]+=1
            g[f"timing_{d}"]+=1
            g["different_hourly_flow"]+=int(d!=p)
            g["different_price_volume_sign"]+=int(d!=w)
        assert sum(c.values())==720
        months[str(year)]=dict(minute_sha256=ms,hour_sha256=hs,coverage=dict(c),contrast=dict(g))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),months=months),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
