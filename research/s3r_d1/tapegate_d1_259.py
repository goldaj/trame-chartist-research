"""Count independent origins allowed by sparse signed-tape coverage."""
import argparse,json
from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
PROTOCOL="2f539e0129dfabcff652ffd2d3b50c951ffe75d6"
LOTS=(252,254,257,258)
def sha(x): return sha256(x).hexdigest()
def audit(root,out):
    days={}
    pins={}
    for i in LOTS:
        b=(root/f"daily{i}/metrics.json").read_bytes()
        pins[str(i)]=sha(b)
        m=json.loads(b)
        assert not m["trained"]
        source=m["days"] if "days" in m else {"2019-10-10":m}
        for d,r in source.items():
            assert d not in days
            q=r.get("domain_qualified",False)
            if q:
                p=root/"twoside_sources"/f"bitfinex-{d}T18-00-24-00Z.json"
                b=p.read_bytes()
                assert len(b)==r["size_bytes"] and sha(b)==r["source_sha256"]
                assert all(x["domain_qualified"] for x in r["hours"]) and len(r["hours"])==6
            cmp=r.get("binance_hourly_signs",{}).get("0",{})
            cmp=cmp.get("aligned",cmp)
            days[d]=dict(status=r["status"],qualified=q,bytes=r.get("size_bytes",0),
                         matches=cmp.get("same",0),hours=cmp.get("matched",0))
    good=sum(i["qualified"] for i in days.values())
    hrs=sum(i["hours"] for i in days.values())
    assert hrs==6*good
    first=date(2019,1,1)
    ttl=sum((first+timedelta(days=i)).weekday()==3 for i in range(365))
    o=dict(protocol=PROTOCOL,implementation_sha256=sha(Path(__file__).read_bytes()),lot_result_sha256=pins,
           days=days,origins_upper_bound=good,matched_hours=hrs,aligned_sign_count=sum(i["matches"] for i in days.values()),
           transferred_bytes=sum(i["bytes"] for i in days.values()),optimistic_2019_thursdays=ttl,train_min=90,
           optimistic_shortfall=max(0,90-ttl),fit_allowed=ttl>=90,trained=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(o,sort_keys=True,indent=2)+"\n")
    print(json.dumps({k:o[k] for k in ("origins_upper_bound","matched_hours","aligned_sign_count","transferred_bytes","optimistic_2019_thursdays","optimistic_shortfall")}))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    audit(Path("."),a.out)
