import csv,sys,json,datetime as dt,hashlib
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
z=np.load(p);t=z['t'];assert max(t)<1640995200 and np.all(np.diff(t)>0)
y=z['y'].astype(bool); base=z['additive']>z['prior']; orig=t-86400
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
 op=int(pub.timestamp())//86400*86400+86400
 sign=lambda x:(x>0)-(x<0)
 diff={n: sign(int(ra['weekly_change_usd_mn']))!=sign(int(ra['wednesday_usd_mn'])-int(pr[n]['wednesday_usd_mn'])) for n,ra in v.items()}
 select['all'].append(op)
 if diff['reverse_repo_total']:select['repo'].append(op)
 if any(diff.values()):select['any'].append(op)
w=np.where(y,.5/sum(y),.5/sum(~y));out={}
for H in [1,3]:
 out[H]={}
 for k,raw in select.items():
  S=np.array(raw);a=np.any((orig[:,None]>=S)&(orig[:,None]<S+H*86400),axis=1)
  e=a&(base!=y)
  out[H][k]=dict(editions=len(raw),covered=int(sum(a)),errors=int(sum(e)),oracle=float(100*np.sum(w*((base==y)|e))))
print(json.dumps(dict(n=len(orig),base=float(100*np.sum(w*(y==base))),out=out)))
