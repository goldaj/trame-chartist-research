from datetime import datetime,timezone
from pathlib import Path
import numpy as np,json
from research.token_grammar import triscope as tr
D=86400
a,pin=tr.daily_record(Path("."),38)
assert pin=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
t,y,p,q=[a[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%D==0)
o=t-D
source=[datetime.fromtimestamp(int(v)-D,timezone.utc) for v in o]
dates={'2019-06-01','2020-03-01','2020-06-01','2020-09-01','2020-12-01','2021-11-01'}
masks={'verified_six':np.array([v.date().isoformat() in dates for v in source]),'all_free_theoretical':np.array([v>=datetime(2019,4,1,tzinfo=timezone.utc) and v.day==1 for v in source])}
base=q>p
def ba(h):return float(.5*(h[y].mean()+(~h[~y]).mean()))
r={"base":ba(base),"positive":int(y.sum()),"negative":int((~y).sum())}
for k,z in masks.items():
    c=z&(base!=y)
    exact=np.where(c,y,base)
    r[k]=dict(covered=int(z.sum()),possible_fixes=int(c.sum()),ideal=ba(exact),ceiling_ignorant_labels=ba(base)+int(z.sum())*.5/min(y.sum(),(~y).sum()))
print(json.dumps(r))
