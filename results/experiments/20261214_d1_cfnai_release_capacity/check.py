import sys,json,hashlib,calendar
from datetime import datetime,timezone,timedelta
from pathlib import Path
import numpy as np
import openpyxl
f,p=map(Path,sys.argv[1:])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6fcfff4b93ccf9699f0ce5180cf584e870d92596e764e60420a53aa007957afd"
assert hashlib.sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
v=openpyxl.load_workbook(f,read_only=True,data_only=True)
ed=list(v['release_dates'].iter_rows(min_row=19,max_row=53,max_col=3,values_only=True))
assert len(ed)==35 and all(x[0].year<2022 for x in ed)
z=np.load(p);t=z['t'];assert len(t)==1826 and (t<1640995200).all() and (np.diff(t)==86400).all()
O=t//86400-1; y=z['y'].astype(bool); base=z['additive']>z['prior']
weights=np.where(y,50/y.sum(),50/(~y).sum());e=y!=base
base_ba=float(weights[~e].sum())
day=lambda d:int(d.replace(tzinfo=timezone.utc).timestamp())//86400
idx={k:i for i,k in enumerate(O)}
out={}
for n in (1,3):
 def dates(j):return {j+2+d for d in range(n)}
 def complete(j):return dates(j).issubset(idx)
 eligible=[r for r in ed if complete(day(r[0]))]
 def calc(jj):
  a=np.asarray(sorted({idx[d] for j in jj for d in dates(j)}),int)
  return int(a.size),int(e[a].sum()),base_ba+float(weights[a][e[a]].sum())
 refs=[[day(u) for j in range(1,calendar.monthrange(d.year,d.month)[1]+1) for u in [d.replace(day=j)] if u.weekday()==d.weekday() and complete(day(u))] for d,_,_ in eligible]
 rng=np.random.default_rng(42)
 pc=np.array([calc([rng.choice(q) for q in refs]) for _ in range(1024)])
 ids={h for d,_,_ in eligible for h in dates(day(d))}
 wrong={h for _,_,d in eligible for h in dates(day(d)) if h in idx}
 leak=sum(h<day(d)+2 for d,_,a in eligible for h in dates(day(a)) if h in idx)
 out[n]=dict(n_ed=len(eligible),excluded=[r[0].date().isoformat() for r in ed if r not in eligible],
             capacity=calc([day(r[0]) for r in eligible]),null=np.quantile(pc[:,2],[.05,.5,.95]).tolist(),
             null_support=[int(pc[:,0].min()),int(pc[:,0].max())],construction_pre_release_origins=leak,
             nominal_only=len(wrong-ids))
print(json.dumps(dict(base=base_ba,analysis=out)))
