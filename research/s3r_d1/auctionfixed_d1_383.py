"""Separate fixed-rate nominal notes from Treasury floating-rate notes."""
import argparse,json,subprocess
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path
from statistics import median
from urllib.parse import urlparse
from auctionladder_d1_379 import C,F,U,TENORS,match
P="bdd1df7e11f3458a6d9815186d8c82b4d70a31b7"
def digest(x):return sha256(x).hexdigest()
def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    res=subprocess.run(["curl","-sSLG","--max-filesize","524288","--max-time","15",
        "-o",str(root/"body.json"),"-w","%{http_code} %{url_effective}\n","--data-urlencode","filter="+F,
        "--data-urlencode","page[size]=250","--data-urlencode","fields="+C+",floating_rate",U],capture_output=True,check=True)
    (root/"status.http").write_bytes(res.stdout)
def run(root):
    raw=(root/"body.json").read_bytes()
    status,url=(root/"status.http").read_text().split()
    assert urlparse(url)._replace(query="").geturl()==U and 0<len(raw)<=524288
    out=dict(cycle="D1-383",protocol=P,fit=False,hour_verified=False,http=int(status),
             endpoint=U,filter=F,fields=C+",floating_rate",sha256=digest(raw),
             implementation_sha256=digest(Path(__file__).read_bytes()))
    if status!="200":return out
    a=json.loads(raw);rows=a["data"]
    assert len(rows)==int(a["meta"]["total-count"])<=250
    before=Path("daily379/private/body.json").read_bytes();older=json.loads(before)["data"]
    def key(r):return tuple(r[k] for k in ("auction_date","original_security_term","cusip"))
    o={key(r):r for r in older};new={key(r):r for r in rows}
    assert len(o)==len(older) and len(new)==len(rows)
    common=o.keys()&new.keys()
    changes=sum(any(o[k][field]!=new[k][field] for field in C.split(",")) for k in common)
    c=[r for r in rows if r["auction_date"]=="2019-01-29" and r["original_security_term"] in ("2-Year","7-Year")]
    case={r["original_security_term"]:r["floating_rate"] for r in c}
    h1=json.loads(Path("exotic467/metrics.json").read_text())["events"]
    agreement={k:({"Yes":"Y","No":"N"}.get(v)==h1[k]["floating_rate"]) for k,v in case.items()}
    days={};types={}
    for term in TENORS:
        rr=[r for r in rows if r["original_security_term"]==term]
        assert all(r["security_type"]=="Note" and r["inflation_index_security"]=="No" and
                   "2017-01-01"<=r["auction_date"]<"2022-01-01" for r in rr)
        types[term]=dict(Counter(r.get("floating_rate") or "missing" for r in rr))
        days[term]=sorted(date.fromisoformat(r["auction_date"]).toordinal() for r in rr if r["floating_rate"]=="No")
        assert len(set(days[term]))==len(days[term])
    ages={t:[match(d,days[t]) for d in days["10-Year"]] for t in TENORS[:2]}
    def desc(x):
        z=[v for v in x if v is not None]
        return dict(n=len(z),min=min(z,default=None),median=median(z) if z else None,max=max(z,default=None))
    return dict(out,previous_sha256=digest(before),kept_keys=len(common),missing_keys=len(o.keys()-new.keys()),
      new_keys=len(new.keys()-o.keys()),common_values_changed=changes,
      types=types,known_pair_agrees=agreement,calendar_common_2_7_fixed_only=len(set(days["2-Year"])&set(days["7-Year"])),
      calendar_availability_fixed_only=dict(reference=len(days["10-Year"]),both=sum(all(v is not None for v in x)
          for x in zip(*ages.values())),age_days={k:desc(v) for k,v in ages.items()}))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("daily383/private")
    if a.fetch:fetch(root)
    print(json.dumps(run(root),sort_keys=True,indent=2))
