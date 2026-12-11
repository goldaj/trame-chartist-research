"""WORLD: comparator provenance for auction reopening status, no BTC input."""
import json,sys
from hashlib import sha256
from pathlib import Path
from datetime import date
from collections import Counter
from decimal import Decimal
from statistics import median
SOURCES=[Path("experiments-local/world_auction_ladder_2015_16/sources/body.json"),Path("daily379/private/body.json")]
def val(x):return Decimal(x["bid_to_cover_ratio"])
def sign(x):return (x>0)-(x<0)
def main():
    grouped={};h={}
    for path in SOURCES:
        raw=path.read_bytes();h[str(path)]=sha256(raw).hexdigest()
        for x in json.loads(raw)["data"]:
            assert "2015-01-01"<=x["auction_date"]<"2022-01-01"
            key=x["original_security_term"]
            grouped.setdefault(key,[]).append(x)
    out={}
    for key,rows in grouped.items():
        stats=Counter();ages=[]
        z=sorted(rows,key=lambda x:x["auction_date"])
        for i,x in enumerate(z):
            day=date.fromisoformat(x["auction_date"]).toordinal()
            def age(p):return day-date.fromisoformat(p["auction_date"]).toordinal()
            earlier=[p for p in z[:i] if 2<=age(p)<=100]
            same=[p for p in earlier if p["reopening"]==x["reopening"]]
            stats["n"]+=1
            if earlier:stats["any_comparator"]+=1
            if not same:continue
            u,v=earlier[-1],same[-1];ages.append(age(v));stats["same_phase"]+=1
            stats["different_source_date"]+=u!=v
            stats["different_sign"]+=sign(val(x)-val(u))!=sign(val(x)-val(v))
            stats["strict_opposite"]+=sign(val(x)-val(u))*sign(val(x)-val(v))<0
        out[key]=dict(stats,phase_age_median=median(ages),phase_age_max=max(ages))
    print(json.dumps(dict(metrics=out,input_hashes=h),sort_keys=True,indent=2))
if __name__=="__main__":main()
