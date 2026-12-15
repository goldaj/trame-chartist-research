from pathlib import Path
from hashlib import sha256
from collections import Counter
import csv,datetime as dt,json,sys,zipfile,io

arc,hist,pred=map(Path,sys.argv[1:4])
pins={"inner":"0a899de2c2adeae414f9420c41ef1e62fbab74f0ff1e516586db4623b2fd451f",
      "hist":"c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de",
      "pred":"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"}
assert sha256(hist.read_bytes()).hexdigest()==pins["hist"] and sha256(pred.read_bytes()).hexdigest()==pins["pred"]
with zipfile.ZipFile(arc) as z:
    data=z.read("obs.,_initial_release_only.csv")
assert sha256(data).hexdigest()==pins["inner"]
def day(s):return dt.date.fromisoformat(s).toordinal()
start=day("2017-01-01");END=day("2022-01-01")
def value(s):
    try:return float(s)
    except ValueError:return None
first={};r=csv.DictReader(io.StringIO(data.decode("utf-8-sig")));counts=Counter()
for x in r:
    counts["raw_rows"]+=1
    d=day(x["period_start_date"]);v=day(x["realtime_start_date"]);p=value(x["DCOILBRENTEU"])
    if not start<=d<END or not v<END:
        counts["excluded_date"]+=1;continue
    assert d<=v
    if p is None:counts["explicit_missing"]+=1;continue
    assert d not in first
    first[d]=(v,p)
base={}
for x in csv.DictReader(hist.open()):
    d=day(x["observation_date"]);p=value(x["DCOILBRENTEU"])
    if start<=d<END and p is not None:assert d not in base;base[d]=p
both=sorted(base.keys()&first.keys())
same=sum(base[d]==first[d][1] for d in both)
batch=Counter(v for v,p in first.values())
lags=Counter(v-d for d,(v,p) in first.items())
import numpy as np
with np.load(pred) as z:T=z["t"]
assert len(T)==1826 and T.max()<1640995200
o=T//86400+day("1970-01-01")-1
assert np.all(np.diff(o)>0)
def last(D,stop,count):
    d=[x for x in D if x<=stop]
    return d[-count:] if len(d)>=count else []
original=sorted(base);vintages=sorted(first)
V={}
for delay in (3,10):
    c=Counter()
    for origin in o:
        k=last(original,origin-delay,2)
        if not k or origin-delay-k[-1]>7:continue
        c["date_only_eligible"]+=1
        if any(d not in first for d in k):c["any_first_missing"]+=1;continue
        if any(first[d][0]>origin for d in k):c["vintage_later_than_origin"]+=1
        if any(first[d][0]+2>origin for d in k):c["inadmissible_safe_cutoff"]+=1
        known=[d for d in vintages if first[d][0]+2<=origin]
        if len(known)>=2:
            c["safe_has_two"]+=1
            if known[-2:]!=k:c["safe_pair_differs"]+=1
            else:
                a,b=k
                c["changed_sign_at_equal_dates"]+=np.sign(base[b]-base[a])!=np.sign(first[b][1]-first[a][1])
    V[str(delay)]={k:int(v) for k,v in c.items()}
print(json.dumps(dict(pins=pins,zip_sha=sha256(arc.read_bytes()).hexdigest(),counts=counts,n_first=len(first),n_base=len(base),same_at_overlap=same,overlap=len(both),release_days=len(batch),batch_size_distribution=Counter(batch.values()),lag_calendar_days=lags,origins=V),indent=2))
