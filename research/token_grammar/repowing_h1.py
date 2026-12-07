"""Small public repo-rate distribution audit under a conservative clock."""
import argparse,json,math
from datetime import datetime,date,time,timedelta,timezone
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="49e5a2e77c225e123d9e4b740ba5724e8740c5cf"
URL="https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=2019-09-13&endDate=2019-09-20"
START=date(2019,9,13); END=date(2019,9,20)
KEYS=("percentPercentile1","percentPercentile25","percentRate","percentPercentile75","percentPercentile99")

def next_weekday(d):
    d+=timedelta(days=1)
    while d.weekday()>=5:d+=timedelta(days=1)
    return datetime.combine(d,time(15),ZoneInfo("America/New_York")).astimezone(timezone.utc)

def row(x):
    d=date.fromisoformat(x["effectiveDate"])
    assert START<=d<=END and d.weekday()<5 and x["type"]=="SOFR"
    rr=[float(x[k]) for k in KEYS]
    assert all(map(math.isfinite,rr)) and rr==sorted(rr)
    volume=float(x["volumeInBillions"]); assert math.isfinite(volume) and volume>0
    return d,100*((rr[-1]-rr[2])-(rr[2]-rr[0])),x.get("revisionIndicator")

def check():
    x=dict(zip(KEYS,[1,2,3,4,6]),type="SOFR",effectiveDate="2019-09-13",volumeInBillions=100)
    assert row(x)[1]==100
    assert next_weekday(START).isoformat()=="2019-09-16T19:00:00+00:00"
    x["percentRate"]=10
    try:row(x)
    except AssertionError:pass
    else:raise AssertionError("unordered quantiles accepted")
    return 3

def run(root,fetch):
    passed=check()
    root.mkdir(exist_ok=True,parents=True)
    file=root/"sofr.body"; meta=root/"sofr.meta"
    if fetch and not meta.exists():meta.write_text(json.dumps(acquire(URL,file,65536)))
    z=json.loads(meta.read_text())
    out=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=passed,**z)
    if z.get("status")==200 and file.exists():
        b=file.read_bytes();out.update(bytes=len(b),source_sha256=sha256(b).hexdigest())
        try:
            a=json.loads(b)["refRates"]
            assert 0<len(a)<=6
            q=[row(x) for x in a]; ds=sorted(r[0] for r in q);assert len(ds)==len(set(ds))
            wings=[r[1] for r in q]; flags=sorted({str(r[2]) for r in q})
            out.update(n_obs=len(ds),first_value_day=str(ds[0]),last_value_day=str(ds[-1]),
                       wing_bounds_bps=[round(min(wings),6),round(max(wings),6)],revision_flags=flags,
                       first_date_gate=next_weekday(ds[0]).isoformat())
        except (ValueError,TypeError,KeyError,AssertionError) as e:
            out["qualification_error"]=type(e).__name__
            try:out["available_fields"]=sorted(json.loads(b)["refRates"][0])
            except (ValueError,TypeError,KeyError,IndexError):pass
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.fetch),indent=2,sort_keys=True))
