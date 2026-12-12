from pathlib import Path
import sys,json,hashlib
from urllib.request import urlopen
from urllib.parse import urlencode
src="https://publicreporting.cftc.gov/resource/gpe5-46if.json"
q={"$select":"report_date_as_yyyy_mm_dd,cftc_contract_market_code,open_interest_all",
   "$where":"cftc_contract_market_code in ('133741','133742') and report_date_as_yyyy_mm_dd between '2021-05-04T00:00:00' and '2021-12-28T00:00:00'",
   "$order":"report_date_as_yyyy_mm_dd,cftc_contract_market_code","$limit":"80"}
with urlopen(src+"?"+urlencode(q),timeout=10) as f:
    assert f.geturl().startswith(src+"?")
    raw=f.read(25001)
assert len(raw)<=25000
clock=json.loads(Path(sys.argv[1]).read_text())
d={i["observed"]:{} for i in clock}
for r in json.loads(raw):
    a=r["report_date_as_yyyy_mm_dd"][:10];c=r["cftc_contract_market_code"];n=int(r["open_interest_all"])
    assert a in d and c in ("133741","133742") and c not in d[a] and n>=0
    d[a][c]=n
assert all(len(a)==2 for a in d.values())
check={"2021-05-04":(8306,2965),"2021-05-11":(8259,5203),"2021-05-18":(9160,32865),
       "2021-05-25":(8893,37049),"2021-06-01":(7318,13050),"2021-06-08":(7566,21144),
       "2021-06-29":(6788,15481),"2021-07-06":(6889,16228),"2021-08-31":(6362,14637)}
def values(z):return tuple(z[k] for k in ("133741","133742"))
mis=[k for k,v in check.items() if values(d[k])!=v]
take=[x["observed"] for x in clock if x["gate"]<"2022-01-01"]
from collections import Counter
sign=lambda n:(n>0)-(n<0)
c=Counter();flips=[];standard_diff=[]
for f,g in zip(take,take[1:]):
    a,b=[y-x for x,y in zip(values(d[f]),values(d[g]))]
    x,y,z=sign(a+b),sign(50*a+b),sign(a)
    c[str((x,y,z))]+=1
    if x!=y:flips.append(g)
    if y!=z:standard_diff.append(g)
Path(sys.argv[2]).write_bytes(raw)
print(json.dumps(dict(n=len(d),checkpoint_n=len(check),mismatch=mis,eligible=len(take),
    sha=hashlib.sha256(raw).hexdigest(),flip_count=len(flips),standard_diff=len(standard_diff),
    directions=dict(c)),sort_keys=True))
