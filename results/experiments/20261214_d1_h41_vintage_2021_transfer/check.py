import sys,json,csv,hashlib
from pathlib import Path
from datetime import datetime
import numpy as np
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(p);t=z['t'];assert len(t)==1826 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=z['y'].astype(bool);o=t-86400
err=(z['additive']>z['prior'])!=y
w=np.where(y,50/sum(y),50/sum(~y));out={};ed={}
for f in sys.argv[2:]:
 for a in csv.DictReader(open(f)):
  k=a['archive'];ed.setdefault(k,{'clock':a['release_utc_scheduled'],'v':{}})['v'][a['field']]=(int(a['weekly_change_usd_mn']),int(a['wednesday_usd_mn']))
keys=sorted(ed); assert len(keys)==52
rows=[]
for q,k in zip(keys,keys[1:]):
 v=ed[k]; delta=v['v']; past=ed[q]['v']
 has=any(a*(b-past[f][1])<0 for f,(a,b) in delta.items() if f not in ('foreign','others'))
 if v['clock']:
  m=datetime.fromisoformat(v['clock']); stamp=int(m.timestamp())
 else:
  from datetime import timedelta
  from zoneinfo import ZoneInfo
  m=datetime.strptime(k,'%Y%m%d').replace(tzinfo=ZoneInfo('America/New_York')); stamp=int((m+timedelta(days=1)).timestamp())
 start=stamp//86400*86400+86400
 win=(o>=start)&(o<start+3*86400)
 if sum(win)!=3: continue
 rows.append((m.month,m.hour,has,int(sum(err&win)),float(w[err&win].sum())))
rng=np.random.default_rng(16)
for name,rows0 in [('q1',[v for v in rows if v[0]<=3]),('apr_dec',[v for v in rows if v[0]>=4])]:
 n,h,mask,e,x=map(np.asarray,zip(*rows0))
 groups=[(n==mm) for mm in np.unique(n)]
 a=float(sum(x[mask]));sims=[]
 for _ in range(4096):
  sims.append(sum(sum(x[g][rng.permutation(mask[g])]) for g in groups))
 out[name]=dict(editions=len(n),active=int(sum(mask)),errors=int(sum(e[mask])),delta=a,placebo=np.quantile(sims,[.05,.5,.95]).tolist(),upper=(1+sum(v>=a-1e-12 for v in sims))/(1+len(sims)))
print(json.dumps(dict(base=float(w[~err].sum()),groups=out)))
