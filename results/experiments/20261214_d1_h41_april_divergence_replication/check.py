import csv, hashlib, itertools, json, sys
from pathlib import Path
from datetime import datetime
import numpy as np
from collections import defaultdict

f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(f); t=z['t']; assert len(t)==1826 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=z['y'].astype(bool); o=t-86400
err=(z['additive']>z['prior'])!=y
w=np.where(y,.5/sum(y),.5/sum(~y))
ed=defaultdict(dict)
for f in sys.argv[2:]:
 with open(f) as src:
  for a in csv.DictReader(src):
   ed[a['release_utc_scheduled']][a['field']]=(int(a['weekly_change_usd_mn']),int(a['wednesday_usd_mn']))
v=sorted(ed); assert len(v)==17 and all(len(ed[d])>=4 for d in v)
rows=[]
for p,d in zip(v,v[1:]):
 tm=datetime.fromisoformat(d)
 start=(int(tm.timestamp())//86400+1)*86400
 mask=(o>=start)&(o<start+3*86400)
 assert sum(mask)==3
 s={k for k,(g,q) in ed[d].items() if k not in ('foreign','others') and g*(q-ed[p][k][1])<0}
 rows.append((tm.month,s,int(sum(err&mask)),100*float(w[err&mask].sum())))
def evaluate(group):
 selected=[i for i in group if rows[i][1]]
 pool=itertools.combinations(group,len(selected))
 sims=[sum(rows[i][3] for i in a) for a in pool]
 v=sum(rows[i][3] for i in selected)
 return dict(editions=len(selected),days=3*len(selected),errors=sum(rows[i][2] for i in selected),gain=v,
             combinations=len(sims),placebo=list(np.quantile(sims,[.05,.5,.95])),
             exact_tail=sum(s>=v-1e-12 for s in sims)/len(sims))
print(json.dumps(dict(base=100*float(w[~err].sum()),q1=evaluate(range(11)),apr=evaluate(range(11,16)))))
