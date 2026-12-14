import csv,sys,json
from pathlib import Path
p,q,r=map(Path,sys.argv[1:4])
with p.open() as f:
 for h in f:
  if h.startswith('"date"'):break
 else:raise ValueError('Valet header missing')
 fx={d['date'] for d in csv.DictReader(f,fieldnames=('date','CHF','JPY','USD')) if d['date'] and all(d[n] for n in ('CHF','JPY','USD'))}
def dates(f):
 with f.open() as s:return {d for d,v in csv.reader(s) if '2017-05-01'<=d<'2022-01-01' and float(v)>0}
vix=dates(q);bond=dates(r);assert min(fx)>='2017-05-01' and max(fx)<'2022-01-01'
common=fx&vix&bond;union=fx|vix|bond
cross=sorted(common);M=[{d:i for i,d in enumerate(sorted(cal))} for cal in (fx,vix,bond)]
consec=[(i,j) for i,j in zip(cross[:-1],cross[1:]) if all(m[j]==m[i]+1 for m in M)]
print(json.dumps(dict(fx=len(fx),vix=len(vix),bond=len(bond),union=len(union),common=len(common),transitions=len(consec),
 present_fx_for_vix=len(fx&vix),present_fx_for_bond=len(fx&bond),only_fx=len(fx-vix-bond),only_bond=len(bond-fx-vix),only_vix=len(vix-fx-bond),after_cohort_bound=len({d for d in common if d>='2020-01-01'}),nonidentical=len(union-common))))
