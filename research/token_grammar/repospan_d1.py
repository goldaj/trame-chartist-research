"""One bounded official SOFR history, no forecast."""
import argparse,json,math
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path
from statistics import median,quantiles
from urllib.parse import urlencode
from research.token_grammar.repowing_h1 import check,KEYS
from research.token_grammar.dealerstamp_d1 import acquire

PROTOCOL="106c8f1b08300d250cbd759fc7e6775525e77ba1"
START=date(2018,4,2);END=date(2021,12,29)
URL="https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?"+urlencode(
    dict(startDate=str(START),endDate=str(END)))
PIN="5fd1854bb1d5a2a6ce65cc323ea2eba26139b288a2e10eb2bc4880bea36dcc2b"

def records(b):
    ans={}
    for x in json.loads(b)["refRates"]:
        d=date.fromisoformat(x["effectiveDate"])
        assert START<=d<=END and d.weekday()<5 and d not in ans and x["type"]=="SOFR"
        r=[float(x[k]) for k in KEYS]
        vol=float(x["volumeInBillions"])
        assert all(map(math.isfinite,r)) and r==sorted(r) and vol>0 and math.isfinite(vol)
        ans[d]=(r,vol,x.get("revisionIndicator"))
    assert ans
    return ans

def run(root,small,fetch):
    passed=check()
    b0=small.read_bytes();assert sha256(b0).hexdigest()==PIN
    pilot=records(b0);assert len(pilot)==6
    root.mkdir(exist_ok=True,parents=True)
    file=root/"sofr.body"; meta=root/"sofr.meta"
    if fetch and not meta.exists():meta.write_text(json.dumps(acquire(URL,file,512*1024)))
    z=json.loads(meta.read_text())
    out=dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=passed,**z)
    if z.get("status")==200 and file.exists():
        b=file.read_bytes();out.update(bytes=len(b),source_sha256=sha256(b).hexdigest())
        try:
            a=records(b)
            assert all(a.get(d)==v for d,v in pilot.items())
            ds=sorted(a);wings=[100*((r[-1]-r[2])-(r[2]-r[0])) for r,_,_ in a.values()]
            q=quantiles(wings,n=4,method="inclusive")
            out.update(n_obs=len(ds),first_value_day=str(ds[0]),last_value_day=str(ds[-1]),
                       by_year=dict(Counter(d.year for d in ds)),exact_overlap_days=len(pilot),
                       wing_quartiles_bps=[round(v,5) for v in (q[0],median(wings),q[2])],
                       revision_flags=dict(Counter(str(a[d][2]) for d in ds)))
        except (ValueError,TypeError,KeyError,AssertionError) as e:
            out["qualification_error"]=type(e).__name__
            # Diagnostics only: still reject the complete series on this pass.
            rows=json.loads(b).get("refRates",[])
            errors=Counter(); bad_days=set()
            for row in rows:
                for k in (*KEYS,"volumeInBillions"):
                    try: float(row[k])
                    except (ValueError,TypeError,KeyError):
                        errors[k]+=1
                        bad_days.add(row.get("effectiveDate"))
            out.update(rows_returned=len(rows),nonnumeric_field_counts=dict(errors),
                       dates_with_nonnumeric_fields=sorted(str(x) for x in bad_days))
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--pilot",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.pilot,a.fetch),indent=2,sort_keys=True))
