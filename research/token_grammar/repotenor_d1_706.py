"""D1-706 settlement-date decomposition of one bounded NY Fed repo episode."""
import json
from hashlib import sha256
from pathlib import Path
import sys
PROTOCOL="f4432fd888f04db7c28be40001dff006835754b2"
H1="d6e3772baa284b19a91a591d5c00b0cb6d772a2e1221ac86bd729ffe3271547c"
D1="dd112f9061b73c68550330dad94fde09418c09ca6886a7d0b6516f69903f756e"
CAP=[(75,30),(75,0),(100,60),(100,60),(100,0)]
TARGET=["2019-09-"+str(d) for d in (24,25,26,27,30)]
S=1_000_000_000
def source(p,h):
    b=Path(p).read_bytes()
    assert len(b)<120000 and sha256(b).hexdigest()==h
    rows=json.loads(b)["repo"]["operations"]
    assert {r["operationType"] for r in rows}=={"Repo","Reverse Repo"}
    rows=[r for r in rows if r["operationType"]=="Repo"]
    for r in rows:
        assert r["operationDate"]==r["settlementDate"]<r["maturityDate"]
        assert r["auctionStatus"]=="Results"
        for a,b in (("totalAmtSubmitted","amtSubmitted"),("totalAmtAccepted","amtAccepted")):
            assert sum(x[b] for x in r["details"])==r[a]
    return rows
def audit(p,q):
    a=source(p,H1);b=source(q,D1)
    assert len(a)==5 and len(b)==8 and max(r["operationDate"] for r in a)<TARGET[0]
    assert len({r["operationId"] for r in a+b})==len(a+b)
    out=[];previous=None
    for d,(cap,capterm) in zip(TARGET,CAP,strict=True):
        today=[r for r in b if r["settlementDate"]==d]
        active=[r for r in a+b if r["settlementDate"]<=d<r["maturityDate"]]
        z,=[r for r in today if r["term"]=="Overnight"]
        h=[r for r in today if r["term"]=="Term"]
        assert len(today)==1+len(h) and len(h)==bool(capterm)
        if h: assert h[0]["termCalenderDays"]==14
        assert z["totalAmtAccepted"]<=cap*S and all(r["totalAmtAccepted"]<=capterm*S for r in h)
        volume=sum(r["totalAmtAccepted"] for r in today)
        stock=sum(r["totalAmtAccepted"] for r in active)
        live_term=sum(r["totalAmtAccepted"] for r in active if r["term"]=="Term")
        assert stock==z["totalAmtAccepted"]+live_term
        out.append(dict(date=d,term_flows=len(h),night_calendar_days=z["termCalenderDays"],
            night_demand_to_limit=z["totalAmtSubmitted"]/(cap*S),
            night_awarded_to_limit=z["totalAmtAccepted"]/(cap*S),
            term_demand_to_limit=h[0]["totalAmtSubmitted"]/(capterm*S) if h else None,
            term_awarded_to_limit=h[0]["totalAmtAccepted"]/(capterm*S) if h else None,
            awards_to_first_day_awards=volume/(105*S),stock_to_first_day_stock=stock/(105*S),
            award_change=volume/previous[0]-1 if previous else None,
            overnight_demand_change=z["totalAmtSubmitted"]/previous[1]-1 if previous else None,
            share_term_in_stock=live_term/stock))
        previous=(volume,z["totalAmtSubmitted"])
    return dict(previous_sha256=H1,response_sha256=D1,protocol=PROTOCOL,repo_count=len(b),
      matched_aggregate_columns=2*len(b),asserted_public_receipts=0,rows=out)
if __name__=="__main__":
    print(json.dumps(audit(*sys.argv[1:]),sort_keys=True,indent=2))
