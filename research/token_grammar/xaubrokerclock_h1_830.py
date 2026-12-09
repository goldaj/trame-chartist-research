"""Bounded XAU/USD BID sample audit, no prices or labels emitted."""
import csv,json,sys
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from collections import Counter
import math
PROTOCOL="d59de94d503dd644774243e4461151c02e9ec3b3"
FALLBACK="3ea22d110988ab824570d48efd0a386f2bb420a1"
SOURCE="https://github.com/kevingtlin/Market-Data-Lab/tree/b60bd71d0e34a42cb962daf688ff252e73f409ca/xauusd/bid/m1"
SUMS={"2013_01":"2f99c6a645ea360d9ddfa92ac0506c7be7b6719a77dcb14421025c6ffc5b0a63",
      "2016_10":"e4c38fe65a116ab981d248a2f3926fadb7de59a43a9c877962fb4941f1375101",
      "2020_09":"30f059a05f615ff0c224abd908079115bbdec1c42b210ca59791b01f23ff7a78"}
H=3600


def audit(file,month):
    hours={};prev=None
    with file.open(newline="") as f:
        rows=csv.reader(f)
        assert next(rows)==["timestamp","open","high","low","close"]
        for tt,*fields in rows:
            tick=int(tt);s,millis=divmod(tick,1000);h,minute=divmod(s,H)
            dt=datetime.fromtimestamp(s,timezone.utc)
            assert dt.strftime("%Y_%m")==month and millis==0 and minute%60==0
            assert prev is None or s>prev
            prev=s
            o,hi,lo,c=map(float,fields)
            assert all(map(math.isfinite,(o,hi,lo,c))) and 0<lo<=min(o,c)<=max(o,c)<=hi
            hours.setdefault(h,[]).append((minute//60,hi>lo))
    day=Counter(); active=Counter(); fresh=Counter(); valid={};last5={};n_non=0
    for h,v in sorted(hours.items()):
        if [m for m,x in v]!=list(range(60)):continue
        wd=datetime.fromtimestamp(h*H,timezone.utc).strftime("%a")
        moves=[m for m,x in v if x]
        day[wd]+=1; active[wd]+=bool(moves)
        fresh[wd]+=bool(moves and 59-moves[-1]<=4)
        valid[h]=bool(moves); last5[h]=bool(moves and 59-moves[-1]<=4)
        n_non+=len(moves)
    chain=lambda n:sum(all(last5.get(h-j,False) for j in range(n)) for h in valid)
    lag=lambda n:sum(all(last5.get(h-j,False) for j in range(n+1)) for h in valid)
    return dict(hourly_total=len(hours),exact_hours=len(valid),any_movement=sum(valid.values()),last5_movement=sum(last5.values()),
                minutes_movement=n_non,weekday_exact=dict(day),weekday_any_movement=dict(active),
                weekday_last5=dict(fresh),fresh_chains={str(n):[chain(n),lag(n)] for n in (1,5,12)})


def run(folder):
    assert (12*H+H,12*H+2*H)==(13*H,14*H)
    x={}
    for month,s in SUMS.items():
        p=folder/f"{month}.csv"
        assert sha256(p.read_bytes()).hexdigest()==s
        x[month]=audit(p,month)
    return dict(protocol=PROTOCOL,fallback=FALLBACK,source=SOURCE,sha=SUMS,months=x,btc_fit=False,
                user_release_verified_metadata_only=True)

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
