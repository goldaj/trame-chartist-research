from pathlib import Path
from datetime import datetime
import csv,hashlib,sys,json
import numpy as np
Q,R,N=map(Path,sys.argv[1:4])
pins=["2397505c90d92eabeb5d5d252c966ce1a83b15fb46937eeffb2d23220b2d8867","9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c","edcf1c8be9622f3cd92eb7de1847aefc3977e2118e2ff9af67f46614a5c306a7"]
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in (Q,R,N)]==pins
def load(file,k,format):
 d={}
 for r in csv.DictReader(file.open()):
    t=datetime.strptime(r['Date'],format).date().isoformat()
    if not t.startswith('2020'):continue
    try:v=float(r[k])
    except ValueError:continue
    assert t not in d and np.isfinite(v)
    d[t]=v
 return d
r=load(R,'10 YR','%m/%d/%y');n=load(N,'10 Yr','%m/%d/%Y')
A=json.loads(Q.read_bytes())['data']
nom={x['auction_date']:float(x['high_yield']) for x in A if x['inflation_index_security']=='No' and x['security_term'].startswith(('9-Year','10-Year'))}
real={x['auction_date']:float(x['high_yield']) for x in A if x['inflation_index_security']=='Yes' and x['auction_date'].startswith('2020')}
out=[];miss=0
for d,y in sorted(real.items()):
    m=max(k for k in nom if k<d)
    if d not in r or d not in n or m not in n:miss+=1;continue
    pseudo=nom[m]-y;benchmark=n[d]-r[d]
    timing=n[m]-n[d];basis_nom=nom[m]-n[m];basis_real=y-r[d]
    assert np.isclose(pseudo-benchmark,timing+basis_nom-basis_real,rtol=0,atol=1e-14)
    out.append((pseudo,benchmark,pseudo-benchmark,timing,basis_nom,basis_real))
x=100*np.array(out);y=np.diff(x[:,:2],axis=0)
print(json.dumps(dict(pins=pins,n=len(x),missing=miss,median_abs_bp=np.median(abs(x[:,2:]),axis=0).tolist(),
    max_abs_bp=abs(x[:,2:]).max(0).tolist(),opposite_intervals=int(sum(y[:,0]*y[:,1]<0)),intervals=len(y)),indent=2))
