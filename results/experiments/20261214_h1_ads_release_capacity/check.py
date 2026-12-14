import sys,hashlib,json,calendar
from pathlib import Path
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
from collections import Counter
import openpyxl
import numpy as np
x,p=map(Path,sys.argv[1:])
def pin(f,h):
 z=hashlib.sha256()
 with f.open('rb') as r:
  for b in iter(lambda:r.read(2*1024**2),b''):z.update(b)
 assert z.hexdigest()==h
pin(x,'f313eec785d046507bce53c6989a712d0fe195463c8b8e2382f7edfcd6a55cbe')
pin(p,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
w=openpyxl.load_workbook(x,read_only=True,data_only=True,keep_links=False)
headers=next(w.active.iter_rows(max_row=1,values_only=True))
D=[datetime.strptime(s[-6:],'%m%d%y').date() for s in headers[1:]]
D=[d for d in D if 2017<=d.year<=2021]; assert len(D)==len(set(D))==439
z=np.load(p);t=z['t'];assert (t<1640995200).all() and len(t)==43800
O=t//3600-1; y=z['y'].astype(bool); base=z['cut']>z['prior']
weights=np.where(y,50/y.sum(),50/(~y).sum());e=y!=base
base_ba=float(weights[~e].sum());idx={h:i for i,h in enumerate(O)}
NY=ZoneInfo('America/New_York')
def hour(d):return int(datetime.combine(d+timedelta(days=1),time(0),NY).timestamp())//3600
out={}
for n in (12,24,48):
 def win(d):
  start=hour(d); return [idx.get(h) for h in range(start,start+n)]
 good=[d for d in D if None not in win(d)]
 groups=Counter((d.year,d.month,d.weekday()) for d in good)
 banks=[]
 for (y0,m,k),q0 in groups.items():
  g=[datetime(y0,m,z).date() for z in range(1,calendar.monthrange(y0,m)[1]+1)]
  banks.append((np.array([win(d) for d in g if d.weekday()==k and None not in win(d)]),q0))
 def calc(n0):
  a=np.unique(np.concatenate(n0)); j=e[a];return [len(a),int(sum(j)),base_ba+float(weights[a[j]].sum())]
 rng=np.random.default_rng(42)
 pc=np.array([calc([g[rng.choice(len(g),k,replace=False)].flatten() for g,k in banks]) for _ in range(512)])
 out[n]=dict(n_ed=len(good),oracle=calc([win(d) for d in good]),null=np.quantile(pc[:,2],[.05,.5,.95]).tolist(),nsupport=[int(pc[:,0].min()),int(pc[:,0].max())])
print(json.dumps(dict(base=base_ba,analysis=out)))
