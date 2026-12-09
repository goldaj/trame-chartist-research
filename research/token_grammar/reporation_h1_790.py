"""Audit bounded public NY Fed repo response; no BTC or bidder records."""
import argparse
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json

SHA="d6e3772baa284b19a91a591d5c00b0cb6d772a2e1221ac86bd729ffe3271547c"
PROTOCOL="b161b5e44fb99cf0967d839b34c51057af6a8252"
DATES=["2019-09-"+str(d) for d in (17,18,19,20,23)]
NY=ZoneInfo("America/New_York")
UTC=ZoneInfo("UTC")

def audit(raw):
    assert sha256(raw).hexdigest()==SHA and len(raw)<120000
    items=json.loads(raw)["repo"]["operations"]
    assert len(items)==10 and {r["operationType"] for r in items}=={"Repo","Reverse Repo"}
    assert sorted(r["operationDate"] for r in items if r["operationType"]=="Reverse Repo")==DATES
    rows=[]
    for r in sorted(items,key=lambda q:q["operationDate"]):
        if r["operationType"]!="Repo":continue
        d=r["operationDate"]
        assert r["term"]=="Overnight" and r["auctionStatus"]=="Results"
        c=datetime.fromisoformat(d+" "+r["closeTime"]).replace(tzinfo=NY)
        u=datetime.fromisoformat(r["lastUpdated"]).replace(tzinfo=NY)
        s,a=r["totalAmtSubmitted"],r["totalAmtAccepted"]
        assert c.date()==u.date() and u>c and s>=a and a<=75_000_000_000
        z=r["details"]
        assert len(z)==3 and {j["securityType"] for j in z}=={"Treasury","Agency","Mortgage-Backed"}
        assert sum(j["amtSubmitted"] for j in z)==s and sum(j["amtAccepted"] for j in z)==a
        f={}
        for j in z:
            p,k=j["amtSubmitted"],j["amtAccepted"]
            assert p>=k>=0
            f[j["securityType"]]={"rejected_share":(p-k)/(s-a) if s>a else None,
                                 "rejected_rate":(p-k)/p if p else None}
        rows.append(dict(date=d,term_calendar_days=r["termCalenderDays"],close_et=r["closeTime"],
          db_last_updated_et=u.isoformat(),db_last_updated_utc=u.astimezone(UTC).isoformat(),
          db_age_after_close_s=int((u-c).total_seconds()),bid_to_cap=s/75_000_000_000,
          acceptance_rate=a/s,collateral=f))
    assert [r["date"] for r in rows]==DATES
    assert [r["close_et"] for r in rows]==["10:10"]+["08:30"]*4
    return dict(response_sha256=SHA,response_bytes=len(raw),protocol=PROTOCOL,public_receipts_verified=0,
                accepted_repo_rows=len(rows),excluded_reverse_repo_rows=len(rows),rows=rows)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("response",type=Path)
    opt=p.parse_args()
    print(json.dumps(audit(opt.response.read_bytes()),indent=2,sort_keys=True))
