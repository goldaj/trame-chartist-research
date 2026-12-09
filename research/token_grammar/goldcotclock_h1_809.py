"""H1-809: COMEX futures positioning, archived rows vs release schedule."""
from datetime import date
from hashlib import sha256
from pathlib import Path
import json,sys
PROTOCOL="2bc622d2bc5336d64625edec2af04253d1042774"
PLAN=dict(zip(
"2018-12-18 2018-12-24 2018-12-31 2019-01-08 2019-01-15 2019-01-22 2019-01-29 2019-02-05 2019-02-12".split(),
"2018-12-21 2019-02-01 2019-02-05 2019-02-08 2019-02-12 2019-02-15 2019-02-19 2019-02-22 2019-02-26".split()))
def run(p):
    data=p.read_bytes();r=json.loads(data);assert len(r)==len(PLAN)
    rows=[];prev=None
    for v in r:
        d=v["report_date_as_yyyy_mm_dd"][:10]
        assert v["cftc_contract_market_code"]=="088691" and v["market_and_exchange_names"]=="GOLD - COMMODITY EXCHANGE INC."
        assert "100 TROY OUNCES" in v["contract_units"]
        oi=int(v["open_interest_all"]);assert oi>0
        a=int(v["m_money_positions_long_all"])-int(v["m_money_positions_short_all"])
        b=int(v["prod_merc_positions_long"])-int(v["prod_merc_positions_short"])
        val=(a/oi,b/oi)
        delay=(date.fromisoformat(PLAN[d])-date.fromisoformat(d)).days;assert delay>0
        rows.append(dict(situation=d,planned_date=PLAN[d],planned_delay_days=delay,
          sign_managed=(a>0)-(a<0),sign_producer=(b>0)-(b<0),
          opposite_change=None if prev is None else bool((val[0]-prev[0])*(val[1]-prev[1])<0),
          opposed_level=a*b<0))
        prev=val
    assert [x["situation"] for x in rows]==list(PLAN)
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      data_sha256=sha256(data).hexdigest(),data_bytes=len(data),editions=rows,
      opposite_changes=sum(x["opposite_change"] is True for x in rows),opposite_levels=sum(x["opposed_level"] for x in rows),
      btc_score=None),sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
