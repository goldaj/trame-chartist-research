import sys,hashlib,json,calendar,re
from pathlib import Path
from datetime import datetime,time,timedelta,date
from zoneinfo import ZoneInfo
from collections import Counter
import numpy as np
x,p=map(Path,sys.argv[1:])
for path,sha in [(x,'114b07d6bf4c6e7ca7167d7e469a09b72433a7df423bfb2b7ef40358a176a6de'),(p,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')]:
 assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
D=[date.fromisoformat(d) for d in re.findall(r'^\s*(\d{4}-\d{2}-\d{2})\s*$',x.read_text().split('Release Dates:')[-1],re.M) if d<'2022-01-01']
assert len(D)==len(set(D))==175
z=np.load(p);t=z['t'];assert (t<1640995200).all() and len(t)==43800
O=t//3600-1;y=z['y'].astype(bool);base=z['cut']>z['prior'];e=y!=base
NY=ZoneInfo('America/New_York')
def hour(d):return int(datetime.combine(d+timedelta(days=1),time(0),NY).timestamp())//3600
out={}
for yr in (2020,2021):
 h0=int(datetime(yr,1,1,tzinfo=ZoneInfo('UTC')).timestamp())//3600
 h1=int(datetime(yr+1,1,1,tzinfo=ZoneInfo('UTC')).timestamp())//3600
 m=(h0<=O)&(O<h1);idx={h:i for i,h in enumerate(O) if m[i]}
 weights=np.where(y,50/sum(m&y),50/sum(m&~y));base_ba=float(weights[m&~e].sum())
 out[yr]={'base':base_ba,'n':int(sum(m))}
 for n in (12,24,48):
  def win(d):
   start=hour(d); return [idx.get(h) for h in range(start,start+n)]
  good=[d for d in D if d.year==yr and None not in win(d)]
  groups=Counter((d.month,d.weekday()) for d in good)
  banks=[]
  for (mo,k),q0 in groups.items():
   g=[date(yr,mo,j) for j in range(1,calendar.monthrange(yr,mo)[1]+1)]
   banks.append((np.array([win(d) for d in g if d.weekday()==k and None not in win(d)]),q0))
  def calc(n0):
   a=np.unique(np.concatenate(n0)); j=e[a];return [len(a),int(sum(j)),base_ba+float(weights[a[j]].sum())]
  rng=np.random.default_rng(42)
  pc=np.array([calc([g[rng.choice(len(g),k,replace=False)].flatten() for g,k in banks]) for _ in range(1024)])
  real=calc([win(d) for d in good])
  out[yr][n]=dict(n_ed=len(good),oracle=real,null=np.quantile(pc[:,2],[.05,.5,.95]).tolist(),upper_tail=float(np.mean(pc[:,2]>=real[2]-1e-10)),nsupport=[int(pc[:,0].min()),int(pc[:,0].max())],fixed=sum(len(g)==k for g,k in banks),groups=len(banks))
print(json.dumps(out))
