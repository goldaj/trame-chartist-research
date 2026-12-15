from pathlib import Path
from hashlib import sha256
from datetime import date
from decimal import Decimal
import csv,re,json
DAYS=("2020-04-01","2020-07-01","2020-07-08")
M={}; out={}; comparisons={}
def sign(x):return int(x>0)-int(x<0)
for d in DAYS:
    f=Path(d+'.csv')
    if not f.exists() or not f.stat().st_size:
        out[d]={"status":"unavailable"};continue
    stamp=d.replace('-','')
    R=csv.reader(f.open())
    try:
        cols=next(R)
    except StopIteration:
        out[d]={"status":"no_header"}; continue
    if len(cols)!=2 or cols[0].lower() not in ('observation_date','date') or cols[1] not in ("NFCI_"+stamp,"NFCI_"+d):
        out[d]={"status":"vintage_not_verified"};continue
    vals={}
    for t,x in R:
        if not x or x==".":continue
        assert re.fullmatch(r'\d{4}-\d{2}-\d{2}',t) and "2020-02-28"<=t<="2020-07-03" and t<=d and t not in vals
        vals[t]=Decimal(x)
    if not vals:
        out[d]={"status":"no_values"};continue
    idx=sorted(vals);M[d]=vals
    out[d]={"status":"verified_header","sha256":sha256(f.read_bytes()).hexdigest(),"weeks":len(vals),"last_reference":idx[-1],"last_sign":sign(vals[idx[-1]]),"first_positive_reference":next((k for k in idx if vals[k]>0),None),"last_week_age_days":(date.fromisoformat(d)-date.fromisoformat(idx[-1])).days}
for i,d in enumerate(DAYS):
    for e in DAYS[i+1:]:
        if d not in M or e not in M:continue
        T=set(M[d])&set(M[e])
        comparisons[f'{d}_{e}']={"common":len(T),"revised_values":sum(M[d][t]!=M[e][t] for t in T),"changed_sign":sum(sign(M[d][t])!=sign(M[e][t]) for t in T)}
print(json.dumps({"vintages":out,"comparisons":comparisons},indent=2))
