from pathlib import Path
from datetime import date,timedelta
from collections import Counter
import hashlib,json,sys
def get(path):return dict(x.split(',') for x in Path(path).read_text().splitlines())
f=Path(sys.argv[1]);lines=get(f);D=date(2017,1,1);N=(date(2022,1,1)-D).days
assert set(lines)=={(D+timedelta(days=i)).isoformat() for i in range(N) if (D+timedelta(days=i)).weekday()<5}
x={k:float(v) for k,v in lines.items() if v!='.'};assert all(v>0 for v in x.values())
g=Path(sys.argv[2]);g.write_text(''.join(f'{k},{x[k]:.6f}\n' for k in sorted(x)))
v,z,t=map(get,sys.argv[3:6])
raw_cal=sorted(x.keys()|z.keys()|t.keys()|v.keys())
common=[k for k in raw_cal if k in x and k in z and k in t and k in v]
# Guard official VIX calendar: GVZ's known numerical holiday rows are not new sessions.
eligible_cal=sorted((x.keys()|z.keys()|v.keys()|t.keys())-{'2021-04-02','2021-12-24'})
cross=[(i,j) for i,j in zip(eligible_cal,eligible_cal[1:]) if all(i in d and j in d for d in (x,z,t,v))]
days=[k for k in sorted(x) if '2020-04-17'<=k<='2020-04-30']
holiday=[k for k in x if k not in v]
before=lambda k:max(i for i in x if i<k)
out=dict(total=len(lines),numeric=len(x),by_year=dict(Counter(k[:4] for k in x)),missing=len(lines)-len(x),numeric_sha256=hashlib.sha256(g.read_bytes()).hexdigest(),render_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),common_all=len(common),transitions_common=len(cross),ovx_only_vs_vix=holiday,repeated_on_vix_absence=sum(x[k]==x[before(k)] for k in holiday),vix_only=sorted(v.keys()-x.keys()),april_n=len(days),april_min=min(x[k] for k in days),april_max=max(x[k] for k in days),april_max_date=max(days,key=x.get),april20_ratio_previous=x['2020-04-20']/x[before('2020-04-20')],april21_ratio_april20=x['2020-04-21']/x['2020-04-20'])
print(json.dumps(out))
