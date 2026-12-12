from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import json,sys,re
P=Path(sys.argv[1]);P.mkdir(exist_ok=True)
windows=[("2021-01-01","2021-12-29")]
types=("comp","indirect_bidder","direct_bidder","primary_dealer")
fields=["auction_date","record_date","issue_date","cusip","security_type","security_term","pdf_filenm_comp_results","closing_time_comp","bid_to_cover_ratio","reopening"]+[f"{g}_{a}" for g in types for a in ("accepted","tendered")]
def get(z):
    a,b=z
    url="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?"+urlencode({"filter":f"auction_date:gte:{a},auction_date:lte:{b},security_type:eq:Bill,security_term:eq:13-Week","fields":",".join(fields),"page[size]":250,"sort":"auction_date"})
    with urlopen(url,timeout=12) as f:
        assert f.geturl()==url
        raw=f.read(300001)
    assert len(raw)<=300000
    (P/(a+".json")).write_bytes(raw)
    j=json.loads(raw); rs=j["data"]
    assert rs and len(rs)==j["meta"]["total-count"]
    assert all(a<=r["auction_date"]<=b and r["security_type"]=="Bill" and r["security_term"]=="13-Week" for r in rs)
    return sha256(raw).hexdigest(),rs
from decimal import Decimal as D
digest,short=get(windows[0])
raw=Path(sys.argv[2]).read_bytes()
assert sha256(raw).hexdigest()=="74236df49c32b89ab5ed668e0e1640e683a59732f4b63961f0d9766c737e177b"
long=json.loads(raw)["data"]
def panel(rows):
    by={}
    for r in rows:
        day=r["auction_date"]
        assert day not in by and "2021-01-01"<=day<="2021-12-29"
        for a in ("accepted","tendered"):
            assert int(r[f"comp_{a}"])==sum(int(r[f"{k}_{a}"]) for k in types[1:])
        assert re.fullmatch("R_"+day.replace("-","")+r"_\d+\.pdf",r["pdf_filenm_comp_results"])
        by[day]=r
    return by
a,b=panel(short),panel(long)
count=Counter();days=sorted(set(a)&set(b))
def sign(x):return "+" if x>0 else "-" if x<0 else "0"
for d in days:
    x,y=a[d],b[d];assert x["cusip"]!=y["cusip"]
    cov=sign(D(y["bid_to_cover_ratio"])-D(x["bid_to_cover_ratio"]))
    share=sign(int(y["indirect_bidder_accepted"])*int(x["comp_accepted"])-int(x["indirect_bidder_accepted"])*int(y["comp_accepted"]))
    fill=sign(int(y["indirect_bidder_accepted"])*int(x["indirect_bidder_tendered"])-int(x["indirect_bidder_accepted"])*int(y["indirect_bidder_tendered"]))
    count[cov+share]+=1
    count["fill_share_opposite"]+=fill+share in ("+-","-+")
    count["same_close"]+=x["closing_time_comp"]==y["closing_time_comp"]
    count["same_pdf"]+=x["pdf_filenm_comp_results"]==y["pdf_filenm_comp_results"]
print(json.dumps(dict(short=len(a),long=len(b),matched=len(days),short_sha=digest,cell=count),sort_keys=True))
