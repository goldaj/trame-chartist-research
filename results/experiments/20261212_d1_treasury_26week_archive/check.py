from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import json,sys,re
P=Path(sys.argv[1]);P.mkdir(exist_ok=True)
windows=[("2017-01-01","2019-12-31"),("2020-01-01","2020-12-31"),("2021-01-01","2021-12-29")]
types=("comp","indirect_bidder","direct_bidder","primary_dealer")
fields=["auction_date","record_date","issue_date","cusip","security_type","security_term","pdf_filenm_comp_results","closing_time_comp","bid_to_cover_ratio","reopening"]+[f"{g}_{a}" for g in types for a in ("accepted","tendered")]
def get(z):
    a,b=z
    url="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?"+urlencode({"filter":f"auction_date:gte:{a},auction_date:lte:{b},security_type:eq:Bill,security_term:eq:26-Week","fields":",".join(fields),"page[size]":250,"sort":"auction_date"})
    with urlopen(url,timeout=12) as f:
        assert f.geturl()==url
        raw=f.read(600001)
    assert len(raw)<=600000
    (P/(a+".json")).write_bytes(raw)
    j=json.loads(raw); rs=j["data"]
    assert rs and len(rs)==j["meta"]["total-count"]
    assert all(a<=r["auction_date"]<=b and r["security_type"]=="Bill" and r["security_term"]=="26-Week" for r in rs)
    return sha256(raw).hexdigest(),rs
rows=[]
with ThreadPoolExecutor(max_workers=2) as pool:
    for (a,b),(hash_,part) in zip(windows,pool.map(get,windows)):
        rows.extend(part);print(json.dumps(dict(window=a,sha=hash_,n=len(part))))
assert len(rows)==len({(r["auction_date"],r["cusip"]) for r in rows})
c=Counter();prev=None; dates=Counter(r["auction_date"] for r in rows)
for r in rows:
    d=r["auction_date"]
    c["year_"+d[:4]]+=1
    c["record_eq_issue"]+=r["record_date"]==r["issue_date"]
    c["closed_"+r["closing_time_comp"]]+=1
    c["pdf_date_match"]+=bool(re.fullmatch("R_"+d.replace("-","")+r"_\d+\.pdf",r["pdf_filenm_comp_results"]))
    c["reopening_"+r["reopening"]]+=1
    if not all(r[k].isdecimal() for k in fields[-8:]):
        c["missing"]+=1;prev=None;continue
    a,t,ai,ti,ad,td,ap,tp=map(lambda k:int(r[k]),fields[-8:])
    if a!=ai+ad+ap or t!=ti+td+tp or not (ti>0 and a>0):
        c["unreconciled"]+=1;prev=None;continue
    if prev:
        ai0,ti0,a0=prev
        delta_fill=ai*ti0-ai0*ti
        delta_share=ai*a0-ai0*a
        c["transitions"]+=1
        c["opposite"]+=delta_fill*delta_share<0
        c["exact_share"]+=delta_share==0
    prev=(ai,ti,a)
print(json.dumps(dict(aggregates=c,dates=len(dates),duplicates=sum(n>1 for n in dates.values())),sort_keys=True))
