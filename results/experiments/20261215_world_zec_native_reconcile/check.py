from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from collections import Counter
import csv, io, json, zipfile, sys

D=86400000
H=3600000
MONTHS=['2020-12','2021-01']
DPINS=['890953299fe967bf8f8bd293102fbca9753262e229ac6c4cc3f8e42058090b6f',
       '7d825953fa6003881ec5c2901803e886297a7ca8c738f7a451f2f3b497ac7464']
def month(s):
    return int(datetime.fromisoformat(s+'-01').replace(tzinfo=timezone.utc).timestamp())*1000
def read(root,ym,step,n,dpin=None):
    f=Path(root)/f'ZECUSDT-{n}-{ym}.zip'
    check=Path(str(f)+'.CHECKSUM').read_text().split()
    if dpin is not None:assert check[0]==dpin
    b=f.read_bytes();assert check==[sha256(b).hexdigest(),f.name]
    l=month(ym);r=month('2021-01' if ym=='2020-12' else '2021-02')
    audit=Counter()
    rows={}
    reject=set()
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        assert z.namelist()==[f.stem+'.csv']
        for c in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
            assert len(c)==12
            t=int(c[0]); end=int(c[6])
            if not l<=t<r or t%step or end!=t+step-1:
                audit['off_grid']+=1
                continue
            o,h,lo,cl,vol,quote=(Decimal(c[k]) for k in (1,2,3,4,5,7))
            trades=int(c[8])
            assert all(v.is_finite() for v in (o,h,lo,cl,vol,quote)) and trades>=0
            assert 0<lo<=min(o,cl)<=max(o,cl)<=h and vol>=0 and quote>=0
            if t in rows or t in reject:
                audit['dup']+=1
                rows.pop(t,None);reject.add(t)
                continue
            rows[t]=(o,h,lo,cl,vol,quote,trades)
    audit['n']=len(rows);audit['sha256']=check[0]
    return rows,audit
def compose(book,day):
    hours=[book.get(x) for x in range(day,day+D,H)]
    if None in hours:return None
    cols=list(zip(*hours))
    return (cols[0][0],max(cols[1]),min(cols[2]),cols[3][-1],sum(cols[4]),sum(cols[5]),sum(cols[6]))
out={};C={};R={};metrics=Counter()
for ym,dpin in zip(MONTHS,DPINS):
    day,s=read(sys.argv[1],ym,D,'1d',dpin)
    hour,h=read(sys.argv[2],ym,H,'1h')
    agg={k:q for k in day if (q:=compose(hour,k)) is not None}
    if agg:
        z=min(agg); fixture={k:hour[k] for k in range(z,z+D,H)}; del fixture[z+5*H]
        assert compose(fixture,z) is None
    s2=dict(compared=len(agg),excluded_incomplete=len(day)-len(agg))
    for j,key in enumerate(['open','high','low','close','base_volume','quote_volume','trades']):
        s2[key+'_exact']=sum(q[j]==day[k][j] for k,q in agg.items())
    out[ym]=dict(day=dict(s),hours=dict(h),reconciliation=s2)
    C.update(day);R.update(agg)
def sign(x):
    return int(x>0)-int(x<0)
for k in sorted(R):
    if k+D in R:
        metrics['compared']+=1
        metrics['equal_sign']+=sign(R[k+D][3]-R[k][3])==sign(C[k+D][3]-C[k][3])
out['day_to_day']=dict(metrics)
print(json.dumps(out,indent=2))
