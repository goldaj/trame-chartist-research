from datetime import date,timedelta
from pathlib import Path
from decimal import Decimal
import csv,sys,json,hashlib
m=[Path(k) for k in sys.argv[1:]]
def load(p):
 with p.open() as f:
  v=csv.DictReader(f);return {r['date']:{j:(Decimal(x) if x!='.' else None) for j,x in r.items() if j!='date'} for r in v}
d30,d90=map(load,m)
a=date(2017,1,1);z=date(2022,1,1)
assert set(d30)==set(d90)=={(a+timedelta(days=k)).isoformat() for k in range((z-a).days) if (a+timedelta(days=k)).weekday()<5}
pairs={'financial':('RIFSPPFAAD30NB','DCPF3M'),'nonfinancial':('RIFSPPNAAD30NB','DCPN3M'),'asset_backed':('RIFSPPAAAD30NB','RIFSPPAAAD90NB')}
def scope(days):
 out={};full=set(days)
 for n,(a,b) in pairs.items():
  A={d:d30[d][a] for d in days if d30[d][a] is not None};B={d:d90[d][b] for d in days if d90[d][b] is not None}
  K=A.keys()&B.keys();full&=K
  vals=[float(100*(B[d]-A[d])) for d in K]
  out[n]={'overlap':len(K),'only_30':len(A.keys()-B.keys()),'only_90':len(B.keys()-A.keys()),'neither':len(days)-len(A.keys()|B.keys()),'inverted':sum(v<0 for v in vals),'flat':sum(v==0 for v in vals),'range_bp':[min(vals),max(vals)]}
 out['all_six']=len(full)
 return out
print(json.dumps(dict(sha30=hashlib.sha256(m[0].read_bytes()).hexdigest(),sha90=hashlib.sha256(m[1].read_bytes()).hexdigest(),all=scope(list(d30)),march_april_2020=scope([d for d in d30 if '2020-03-01'<=d<='2020-04-30']))))
