import csv, hashlib, itertools, json, sys
from pathlib import Path
from datetime import datetime
import numpy as np
from collections import defaultdict

f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(f); t=z['t']; assert len(t)==43800 and max(t)<1640995200 and np.all(np.diff(t)>0)
y=z['y'].astype(bool); o=t-3600
err=(z['cut']>z['prior'])!=y
w=np.where(y,.5/sum(y),.5/sum(~y))
ed=defaultdict(dict)
for f in sys.argv[2:]:
 with open(f) as src:
  for a in csv.DictReader(src):
   ed[a['release_utc_scheduled']][a['field']]=(int(a['weekly_change_usd_mn']),int(a['wednesday_usd_mn']))
v=sorted(ed); assert len(v)==12 and all(len(ed[d])==4 for d in v)
rows=[]
for p,d in zip(v,v[1:]):
 tm=datetime.fromisoformat(d)
 start=(int(tm.timestamp())//3600+1)*3600
 mask=(o>=start)&(o<start+24*3600)
 assert sum(mask)==24
 s={k for k,(g,q) in ed[d].items() if g*(q-ed[p][k][1])<0}
 rows.append((tm.hour,s,int(sum(err&mask)),100*float(w[err&mask].sum())))
def evaluate(repos):
 selected=[i for i,(_,s,_,_) in enumerate(rows) if ('reverse_repo_total' in s if repos else bool(s-{'reverse_repo_total'}))]
 groups=[[i for i,(h,*_) in enumerate(rows) if h==t] for t in (20,21)]
 pool=[tuple(itertools.combinations(g,len(set(g)&set(selected)))) for g in groups]
 sims=[sum(rows[i][3] for i in a+b) for a,b in itertools.product(*pool)]
 v=sum(rows[i][3] for i in selected)
 return dict(editions=len(selected),hours=24*len(selected),errors=sum(rows[i][2] for i in selected),gain=v,
             combinations=len(sims),placebo=list(np.quantile(sims,[.05,.5,.95])),
             exact_tail=sum(s>=v-1e-12 for s in sims)/len(sims))
print(json.dumps(dict(base=100*float(w[~err].sum()),outside_repos=evaluate(False),repos=evaluate(True))))
