import sys,json,hashlib,calendar
from datetime import datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np
import openpyxl
f,p=map(Path,sys.argv[1:])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6fcfff4b93ccf9699f0ce5180cf584e870d92596e764e60420a53aa007957afd"
assert hashlib.sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
v=openpyxl.load_workbook(f,read_only=True,data_only=True)
ed=list(v['release_dates'].iter_rows(min_row=19,max_row=53,max_col=1,values_only=True))
assert len(ed)==35 and all(x[0].year<2022 for x in ed)
z=np.load(p);t=z['t'];assert len(t)==43800 and (t<1640995200).all() and (np.diff(t)>0).all()
O=t//3600-1; y=z['y'].astype(bool); base=z['cut']>z['prior']
weights=np.where(y,50/y.sum(),50/(~y).sum());e=y!=base
base_ba=float(weights[~e].sum())
NY=ZoneInfo("America/New_York")
def hour(d,guard):
 dt=datetime.combine(d.date()+timedelta(days=int(guard)),time(0 if guard else 9),NY)
 return int(dt.timestamp())//3600
idx={k:i for i,k in enumerate(O)}
out={}
for n in (24,72):
 def dates(j):return set(range(j,j+n))
 def complete(j):return all(h in idx for h in range(j,j+n))
 eligible=[d[0] for d in ed if all(complete(hour(d[0],g)) for g in (0,1))]
 def calc(hs):
  a=np.asarray(sorted(idx[h] for h in hs),int)
  return int(a.size),int(e[a].sum()),base_ba+float(weights[a][e[a]].sum())
 def mask(jj):return {d for j in jj for d in dates(j)}
 nom=mask(hour(d,0) for d in eligible);safe=mask(hour(d,1) for d in eligible)
 refs=[[hour(u,1) for j in range(1,calendar.monthrange(d.year,d.month)[1]+1) for u in [d.replace(day=j)] if u.weekday()==d.weekday() and complete(hour(u,1))] for d in eligible]
 rng=np.random.default_rng(42)
 pc=np.array([calc(mask(rng.choice(q) for q in refs)) for _ in range(1024)])
 out[n]=dict(n_ed=len(eligible),excluded=[r[0].date().isoformat() for r in ed if r[0] not in eligible],
             safe=calc(safe),nominal=calc(nom),union=calc(safe|nom),difference=len(nom-safe),
             null=np.quantile(pc[:,2],[.05,.5,.95]).tolist(),null_support=[int(pc[:,0].min()),int(pc[:,0].max())])
print(json.dumps(dict(base=base_ba,analysis=out)))
