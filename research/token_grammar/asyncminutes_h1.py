"""Audit archive availability versus recorded no-trade observations."""
from calendar import monthrange
from datetime import datetime, timezone
from collections import Counter
import csv
from hashlib import sha256
from io import TextIOWrapper
import json
from pathlib import Path
import zipfile

PROTOCOL="b874228d60469e02e9eb4c2bab0ff5ec72a1decc"
MINUTE=60000
HOUR=60*MINUTE

def source(root, width, month, lo, hi):
    path=root/f"BTCUSDT-{width}-{month}.zip"; step=MINUTE if width=="1m" else HOUR
    h=sha256(path.read_bytes()).hexdigest()
    pin,name=path.with_suffix(".zip.CHECKSUM").read_text().split()
    assert h==pin and name.lstrip("*")==path.name
    rows={}
    with zipfile.ZipFile(path) as z, z.open(path.with_suffix(".csv").name) as stream:
        for cells in csv.reader(TextIOWrapper(stream,encoding="ascii")):
            t,e,n=map(int,(cells[0],cells[6],cells[8]))
            assert lo<=t<hi and (t-lo)%step==0 and e==t+step-1 and n>=0 and t not in rows
            rows[t]=n
    return rows,h

def kind(m,h):
    if h is None:return "absent_both" if not m else "absent_hour_only"
    d=h-sum(m)
    if len(m)==60:return "complete_equal" if d==0 else "complete_conflict"
    return "absent_minutes_deficit" if d>0 else "absent_minutes_equal" if d==0 else "absent_minutes_conflict"

def audit(m,h,lo,hi):
    groups=Counter(); zero=Counter(); missing=Counter(); episode_lengths=Counter(); length=0;returns=0
    for t in range(lo,hi,HOUR):
        q=[]
        for i in range(t,t+HOUR,MINUTE):
            if i not in m:
                length+=1;continue
            if length:
                episode_lengths[length]+=1;returns+=1;length=0
            q.append(m[i])
        k=kind(q,h.get(t)); groups[k]+=1
        zero[k]+=q.count(0);missing[k]+=60-len(q)
    return dict(hour_types=dict(groups),explicit_zeros=dict(zero),missing_minutes=dict(missing),
                missing_run_lengths_with_observed_return=dict(episode_lengths),
                observed_returns=returns,right_censored_run=length)

def check():
    assert kind([1],1)=="absent_minutes_equal"
    assert kind([1],3)=="absent_minutes_deficit"
    assert kind([],None)=="absent_both"
    assert kind([1],0)=="absent_minutes_conflict"
    z=audit({0:0,3*MINUTE:2,59*MINUTE:4},{0:6},0,HOUR)
    assert z["explicit_zeros"]=={"absent_minutes_equal":1} and z["observed_returns"]==2
    assert z["missing_run_lengths_with_observed_return"]=={2:1,55:1}

def run(out):
    check(); report={}
    for year in range(2017,2022):
        month=f"{year}-11";lo=int(datetime(year,11,1,tzinfo=timezone.utc).timestamp())*1000
        hi=lo+monthrange(year,11)[1]*24*HOUR
        m,ms=source(Path("binance_minute_5"),"1m",month,lo,hi)
        h,hs=source(Path("crossvenue02"),"1h",month,lo,hi)
        report[month]=dict(minute_sha256=ms,hour_sha256=hs,**audit(m,h,lo,hi))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),months=report),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
