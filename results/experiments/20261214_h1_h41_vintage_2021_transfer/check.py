import sys,json,csv,hashlib
from pathlib import Path
from datetime import datetime
import numpy as np
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(p);t=z['t'];assert len(t)==43800 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=z['y'].astype(bool);o=t-3600
err=(z['cut']>z['prior'])!=y
w=np.where(y,50/sum(y),50/sum(~y));out={};ed={}
for f in sys.argv[2:]:
 for a in csv.DictReader(open(f)):
  k=a['archive'];ed.setdefault(k,{'clock':a['release_utc_scheduled'],'v':{}})['v'][a['field']]=(int(a['weekly_change_usd_mn']),int(a['wednesday_usd_mn']))
keys=sorted(ed); assert len(keys)==47
rows=[]
for q,k in zip(keys,keys[1:]):
 v=ed[k]; delta=v['v']; past=ed[q]['v']
 has=any(a*(b-past[f][1])<0 for f,(a,b) in delta.items() if f not in ('foreign','others'))
 if not v['clock']:continue
 m=datetime.fromisoformat(v['clock']); start=int(m.timestamp())//3600*3600+3600
 win=(o>=start)&(o<start+86400)
 assert sum(win)==24
 rows.append((m.month,m.hour,has,int(sum(err&win)),float(w[err&win].sum())))
rng=np.random.default_rng(16)
for name,rows0 in [('q1',[v for v in rows if v[0]<=3]),('apr_nov',[v for v in rows if v[0]>=4])]:
 n,h,mask,e,x=map(np.asarray,zip(*rows0))
 groups=[(n==mm)&(h==hh) for mm in np.unique(n) for hh in (20,21)]
 a=float(sum(x[mask]));sims=[]
 for _ in range(4096):
  sims.append(sum(sum(x[g][rng.permutation(mask[g])]) for g in groups))
 out[name]=dict(editions=len(n),active=int(sum(mask)),errors=int(sum(e[mask])),delta=a,placebo=np.quantile(sims,[.05,.5,.95]).tolist(),upper=(1+sum(v>=a-1e-12 for v in sims))/(1+len(sims)))
print(json.dumps(dict(base=float(w[~err].sum()),groups=out)))
