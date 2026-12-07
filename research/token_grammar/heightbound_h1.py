"""Reconcile two independent headers with an interval of daily chain counts."""
import argparse
from datetime import datetime, date, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path

PROTOCOL="3f4f80a346a925c1d629b708589f29e9dd2d19cf"
PIN="d0f9aee7dd93223712a6800768f82b4eed24b716adcce0ac00421b47f4742d43"
START=date(2016,11,22)
END=date(2020,5,11)
CYCLE=210000

def reconcile(x,begin,end,delta):
    keys=[begin+timedelta(days=k) for k in range((end-begin).days+1)]
    assert begin<end and all(k in x for k in keys)
    v=[x[k] for k in keys]
    assert all(type(k)==int and k>=0 for k in v)
    low=sum(v[1:-1]); high=sum(v)
    # Let A,B be the contributions from the starting and ending partial days.
    rem=delta-low
    a,b=v[0],v[-1]
    viable=low<=delta<=high
    projection=[max(0,rem-b),min(a,rem)] if viable else None
    return dict(inclusive_days=len(keys), lower=low, upper=high, anchor_height_delta=delta,
                fits_bound=viable,start_partial_range=projection, unknown_start_full_width=a,
                unknown_start_full_fraction_of_cycle=a/CYCLE)

def check():
    a=date(2016,1,1); d=[a+timedelta(days=k) for k in range(3)]
    m=dict(zip(d,[10,20,30]))
    assert reconcile(m,*d[::2],55)["start_partial_range"]==[5,10]
    assert not reconcile(m,*d[::2],61)["fits_bound"]
    del m[d[1]]
    try: reconcile(m,*d[::2],55)
    except AssertionError: pass
    else: raise AssertionError("missing day accepted")

def main(cache):
    check(); raw=cache.read_bytes();assert sha256(raw).hexdigest()==PIN
    doc=json.loads(raw); out={}
    for x in doc["data"]:
        d=datetime.fromisoformat(x["time"].replace("Z","+00:00"))
        if not START<=d.date()<=END: continue
        assert d.tzinfo==timezone.utc and d.hour==d.minute==d.second==d.microsecond==0
        assert x["asset"]=="btc" and d.date() not in out
        z=x["BlkCnt"]
        assert isinstance(z,str) and z.isdecimal()
        out[d.date()]=int(z)
    print(json.dumps(dict(protocol=PROTOCOL,source_sha256=PIN,fixture_assertions=3,
                          btc_fit=False,**reconcile(out,START,END,190000)),
                     indent=2,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,required=True)
    main(p.parse_args().cache)
