"""D1-728: gold, silver and copper positioning on common CFTC dates."""
import json,sys
from hashlib import sha256
from pathlib import Path
from statistics import median
from research.token_grammar.goldcotclock_h1_809 import PLAN
PROTOCOL="6bc2ef53ed35a627e0761add0c260cbde1587770"
CODES={"088691":"gold","084691":"silver","085692":"copper"}
def frac(a,b,c):return (a-b)/c
def run(gold,peer):
 b1=gold.read_bytes();b2=peer.read_bytes();rows=json.loads(b1)+json.loads(b2)
 assert len(rows)==27 and frac(100,50,250)==frac(200,100,500)
 panel={d:{} for d in PLAN}
 for x in rows:
    d=x["report_date_as_yyyy_mm_dd"][:10];n=CODES[x["cftc_contract_market_code"]];assert n not in panel[d]
    a,b,c=(int(x[k]) for k in ("m_money_positions_long_all","m_money_positions_short_all","open_interest_all"))
    assert c>0 and "COMMODITY EXCHANGE INC." in x["market_and_exchange_names"]
    panel[d][n]=frac(a,b,c)
 assert all(len(v)==3 for v in panel.values())
 d0=None;agg=[];spread=[]
 sg=lambda n:(n>0)-(n<0)
 for d,b in sorted(panel.items()):
    comp=max(b.values())-min(b.values());spread.append(comp)
    delta=None if d0 is None else {k:sg(b[k]-d0[k]) for k in b}
    agg.append(dict(value_date=d,release_plan=PLAN[d],net_signs={k:sg(v) for k,v in b.items()},
      changes=delta,spread_pct_open_interest=100*comp))
    d0=b
 w=[x["changes"] for x in agg[1:]]
 result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
   source_sha256=[sha256(i).hexdigest() for i in [b1,b2]],bytes=len(b1)+len(b2),contract_codes=CODES,
   editions=agg,pairwise_opposite_changes={k:sum(v["gold"]*v[k]<0 for v in w) for k in ("silver","copper")},
   unanimous_changes=sum(len(set(v.values()))==1 for v in w),
   median_width_pct_open_interest=100*median(spread),btc_scores=None)
 print(json.dumps(result,sort_keys=True,indent=2))
if __name__=="__main__":run(*(Path(p) for p in sys.argv[1:]))
