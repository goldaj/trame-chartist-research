"""Measure asynchronous age and availability of nominal Treasury tenor cohorts."""
import argparse,json,re,subprocess
from bisect import bisect_right
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path
from statistics import median
from urllib.parse import urlparse
P="3ba3fd62610b78c6c8b9de0abb55b18d18262130"
U="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
TENORS=("2-Year","7-Year","10-Year")
F="auction_date:gte:2017-01-01,auction_date:lte:2021-12-31,security_type:eq:Note,inflation_index_security:eq:No,original_security_term:in:(2-Year,7-Year,10-Year)"
C="auction_date,cusip,security_type,inflation_index_security,original_security_term,reopening,xml_filenm_comp_results,bid_to_cover_ratio"

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    res=subprocess.run(["curl","-sSLG","--max-filesize","524288","--max-time","15",
        "-o",str(root/"body.json"),"-w","%{http_code} %{url_effective}\n","--data-urlencode","filter="+F,
        "--data-urlencode","page[size]=250","--data-urlencode","fields="+C,U],capture_output=True,check=True)
    (root/"status.http").write_bytes(res.stdout)

def match(d,events):
    i=bisect_right(events,d-2)-1
    return d-events[i] if i>=0 and d-events[i]<=35 else None

def run(root):
    assert match(100,[65,100,105])==35 and match(100,[64,99]) is None
    assert match(100,[98,99])==2 and match(100,[101]) is None
    raw=(root/"body.json").read_bytes()
    status,url=(root/"status.http").read_text().split()
    assert urlparse(url)._replace(query="").geturl()==U and 0<len(raw)<=524288
    out=dict(cycle="D1-379",protocol=P,fit=False,hour_verified=False,http=int(status),
             endpoint=U,filter=F,fields=C,sha256=sha256(raw).hexdigest(),
             implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    if status!="200":return out
    a=json.loads(raw);rows=a["data"]
    assert len(rows)==int(a["meta"]["total-count"])<=250
    stats={};days={};keys=set()
    for term in TENORS:
        rr=[r for r in rows if r["original_security_term"]==term]
        dd=[r["auction_date"] for r in rr]
        assert all(r["security_type"]=="Note" and r["inflation_index_security"]=="No" and
                   "2017-01-01"<=r["auction_date"]<"2022-01-01" for r in rr)
        assert len(set(dd))==len(dd)
        days[term]=sorted(date.fromisoformat(d).toordinal() for d in dd)
        mc=Counter(d[:7] for d in dd)
        stats[term]=dict(count=len(rr),months=len(mc),min_events_per_covered_month=min(mc.values(),default=0),
            max_events_per_covered_month=max(mc.values(),default=0),reopenings=sum(r["reopening"]=="Yes" for r in rr),
            with_result_xml=sum(bool(re.fullmatch(r"R_\d{8}_\d+\.xml",r["xml_filenm_comp_results"] or "")) for r in rr))
        keys.update((r["auction_date"],r["cusip"],r["bid_to_cover_ratio"]) for r in rr)
    assert sum(v["count"] for v in stats.values())==len(rows)
    previous=json.loads(Path("daily374/private/legacy.json").read_text())["data"]
    check=sum((r["auction_date"],r["cusip"],r["bid_to_cover_ratio"]) in keys for r in previous)
    ages={t:[match(d,days[t]) for d in days["10-Year"]] for t in TENORS[:2]}
    common=sum(all(a_ is not None for a_ in pair) for pair in zip(*ages.values()))
    def describe(v):
        z=[x for x in v if x is not None]
        return dict(n=len(z),min=min(z,default=None),median=median(z) if z else None,max=max(z,default=None))
    return dict(out,rows=len(rows),tenors=stats,known_matches=check,availability_simulation=dict(
        both_available=common,reference_events=len(days["10-Year"]),age_days={k:describe(v) for k,v in ages.items()}))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("daily379/private")
    if a.fetch:fetch(root)
    print(json.dumps(run(root),sort_keys=True,indent=2))
