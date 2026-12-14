import csv,sys,json,datetime as dt,hashlib
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
z=np.load(p);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
y=z['y'].astype(bool); base=z['cut']>z['prior']; orig=t-3600
data={}
for f in sys.argv[2:]:
 for r in csv.DictReader(open(f)):
  k=r['archive'];assert 20210101<=int(k)<=20210331
  data.setdefault(k,{})[r['field']]=r
keys=sorted(data)
assert len(keys)==12
select={'all':[],'repo':[],'any':[]}
for q,k in zip(keys,keys[1:]):
 v=data[k];pr=data[q];assert len(v)==len(pr)==4
 g=next(iter(v.values()))
 pub=dt.datetime.fromisoformat(g['release_utc_scheduled'].replace('Z','+00:00'))
 op=int(pub.timestamp())//3600*3600+3600
 sign=lambda x:(x>0)-(x<0)
 diff={n: sign(int(ra['weekly_change_usd_mn']))!=sign(int(ra['wednesday_usd_mn'])-int(pr[n]['wednesday_usd_mn'])) for n,ra in v.items()}
 select['all'].append(op)
 if diff['reverse_repo_total']:select['repo'].append(op)
 if any(diff.values()):select['any'].append(op)
w=np.where(y,.5/sum(y),.5/sum(~y));out={}
for H in [6,24]:
 out[H]={}
 for k,raw in select.items():
  S=np.array(raw);a=np.any((orig[:,None]>=S)&(orig[:,None]<S+H*3600),axis=1)
  W=S+np.where((S%86400)==21*3600,3600,0)
  winter=np.any((orig[:,None]>=W)&(orig[:,None]<W+H*3600),axis=1)
  e=a&(base!=y)
  out[H][k]=dict(editions=len(raw),covered=int(sum(a)),errors=int(sum(e)),removed_by_winter=int(sum(a&~winter)),added_by_winter=int(sum(winter&~a)),errors_removed_by_winter=int(sum((a&~winter)&(base!=y))),errors_added_by_winter=int(sum((winter&~a)&(base!=y))),oracle=float(100*np.sum(w*((base==y)|e))))
print(json.dumps(dict(n=len(orig),base=float(100*np.sum(w*(y==base))),out=out)))
