from datetime import datetime,timedelta
from decimal import Decimal
from pathlib import Path
import re,sys,json
lines=Path(sys.argv[1]).read_text().splitlines();p={}
for s in lines:
    m=re.match(r"^\s*(\d{1,2}/\d{1,2}/2021)\s+(0\.0\d+)\s*(?:$|\s+0\.)",s)
    if not m: continue
    a=datetime.strptime(m[1],"%m/%d/%Y").date()
    v=Decimal(m[2])
    if a in p:assert p[a]==v
    p[a]=v
t=sorted(p);assert len(t)==365 and all(b-a==timedelta(days=1) for a,b in zip(t,t[1:]))
r=Decimal(1)-Decimal(".02")/365
gap=[float(p[s]/(p[t[0]]*r**i)-1) for i,s in enumerate(t)]
print(json.dumps(dict(n=len(p),min_gap_bps=min(gap)*10000,max_gap_bps=max(gap)*10000,max_abs_gap_bps=max(map(abs,gap))*10000,year_pct=float(100*(p[t[-1]]/p[t[0]]-1)),nondecrease=sum(p[b]>=p[a] for a,b in zip(t,t[1:])))))
anchor=Decimal("607039.48515191")/Decimal("638906600")
anchor_date=t[0]-timedelta(days=1)
start=datetime(2021,3,6).date()
gap2=[float(p[s]/(anchor*r**(s-anchor_date).days)-1) for s in t if s>=start]
print(json.dumps(dict(test_days=len(gap2),max_abs_gap_after_filing_bps=max(map(abs,gap2))*10000)))
