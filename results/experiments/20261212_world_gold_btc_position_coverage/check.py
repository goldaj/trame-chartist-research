from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import sys,json
clock=json.loads(Path(sys.argv[1]).read_text())
scopes={"gold":("72hh-3qpy","088691","m_money_positions_long_all","m_money_positions_short_all"),
        "btc":("gpe5-46if","133741","lev_money_positions_long","lev_money_positions_short")}
def source(name):
    dataset,code,l,s=scopes[name]
    d="report_date_as_yyyy_mm_dd";oi="open_interest_all"
    url="https://publicreporting.cftc.gov/resource/"+dataset+".json?"
    q={"$select":",".join((d,oi,l,s)),"$where":f"cftc_contract_market_code='{code}' and {d} between '2021-05-04T00:00:00' and '2021-12-28T00:00:00'","$order":d,"$limit":"40"}
    with urlopen(url+urlencode(q),timeout=10) as f:
        assert f.geturl().startswith(url)
        raw=f.read(25001)
    assert len(raw)<=25000
    rows=json.loads(raw);v={x[d][:10]:tuple(int(x[y]) for y in (oi,l,s)) for x in rows}
    assert len(rows)==len(v)==35 and set(v)=={x["observed"] for x in clock}
    assert all(0<=l<=n and 0<=s<=n and n>0 for n,l,s in v.values())
    return v,sha256(raw).hexdigest()
with ThreadPoolExecutor(max_workers=2) as pool:
    (g,gsha),(b,bsha)=pool.map(source,("gold","btc"))
assert g["2021-06-29"]==(453360,115438,54056) and g["2021-07-06"]==(465811,131218,53258)
assert b["2021-06-29"]==(6788,2291,4357) and b["2021-07-06"]==(6889,2412,4603)
def net(x):
    n,l,s=x;return Fraction(l-s,n)
sign=lambda x:(x>0)-(x<0)
eligible=[x["observed"] for x in clock if x["gate"]<"2022-01-01"]
from collections import Counter
states=Counter()
for i,j in zip(eligible,eligible[1:]):
    a=sign(net(g[j])-net(g[i]));z=sign(net(b[j])-net(b[i]))
    states[str((a,z))]+=1
print(json.dumps(dict(gold_sha=gsha,btc_sha=bsha,n=len(eligible),states=dict(states)),sort_keys=True))
