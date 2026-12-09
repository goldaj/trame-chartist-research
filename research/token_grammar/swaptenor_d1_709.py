"""Read the bounded USD swap-operation snapshot and retain derived aggregates only."""
from collections import defaultdict
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import sys
PROTOCOL="6a9b8f0168a7be630e14e0bfed76f96ca0a44cdb"
SHA="2a9de4b321441be132106983602504c20e5f38da44ad461c1a4da0f99f5d68a2"
SPEC="5dbb331d86b91bfc115be9b5fe9c46735833a4f7280d33e4327e8acf7ad30d2b"

def audit(file):
    b=Path(file).read_bytes()
    assert len(b)==2561 and sha256(b).hexdigest()==SHA
    rows=json.loads(b)["fxSwaps"]["operations"]
    assert len(rows)==8
    groups=defaultdict(dict)
    dates=defaultdict(int);settlement=defaultdict(int);terms=defaultdict(int);delays=[]
    for r in rows:
        assert r["operationType"]=="U.S. Dollar Liquidity Swap" and r["currency"]=="USD"
        t,s,m=[date.fromisoformat(r[k]) for k in ("tradeDate","settlementDate","maturityDate")]
        assert date(2020,3,16)<=t<=date(2020,3,20)
        d=r["termInDays"];a=r["amount"]
        assert (m-s).days==d and (s-t).days>0 and d in (7,84) and a>0
        n=r["counterparty"]
        assert d not in groups[n]
        groups[n][d]=a
        dates[str(t)]+=a;settlement[str(s)]+=a;terms[d]+=a
        delays.append((s-t).days)
    total=sum(terms.values())
    assert len(groups)==4 and all(set(x)=={7,84} for x in groups.values())
    assert sum(settlement.values())==sum(dates.values())==total
    j=groups["Bank of Japan"]; e=groups["European Central Bank"]
    assert [j[k] for k in (7,84)]==[2053000000,30272000000]
    assert [e[k] for k in (7,84)]==[36265000000,75820000000]
    return dict(response_sha256=SHA,schema_sha256=SPEC,protocol=PROTOCOL,valid_rows=len(rows),
      central_banks=len(groups),duration_checks=len(rows),historical_public_receipt_confirmed=0,
      total_usd=total,long_share=terms[84]/total,amount_by_trade_date=dates,
      amount_by_settlement_date=settlement,settlement_lag_calendar_minmax=[min(delays),max(delays)],
      banks={n:dict(world_share=sum(x.values())/total,long_share=x[84]/sum(x.values())) for n,x in groups.items()})
if __name__=="__main__":
    print(json.dumps(audit(sys.argv[1]),sort_keys=True,indent=2))
