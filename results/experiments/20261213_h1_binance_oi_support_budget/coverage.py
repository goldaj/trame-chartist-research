from pathlib import Path
from hashlib import sha256
import numpy as np
import json

p=Path('exotic54/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
H=3600; D=24*H
def epoch(s):return int(np.datetime64(s,'s').astype(int))
with np.load(p) as z:t,y,prior,cut=[z[k].ravel() for k in ('t','y','prior','cut')]
y=y.astype(bool); assert len(y)==43800 and t.max()<epoch('2022-01-01')
origin=t-H
day=origin-origin%D
w=np.where(y,.5/y.sum(),.5/(~y).sum())
ok=(cut>prior)==y
ba=float(w@ok)
assert round(ba*100,3)==55.714
lagged=origin-day>=2*H
attested=np.isin(day,[epoch(s) for s in ('2020-09-01','2021-01-01','2021-06-01','2021-11-01','2021-12-31')])
groups={'five_attested':attested,'all_2021_hypothesis':day>=epoch('2021-01-01'),
        'all_sep2020_hypothesis':day>=epoch('2020-09-01')}
out={}
for n,g in groups.items():
    for k,var_guard in [('oi',True),('ratios',day!=epoch('2021-12-31'))]:
        elig=g&lagged&var_guard
        e=elig&~ok
        gain=float(w@e)
        out[n+'_'+k]=dict(eligible=int(elig.sum()),eligible_pct=100*elig.mean(),
                           errs_by_class=[int((e&(y==i)).sum()) for i in [0,1]],
                           upper=100*(ba+gain),recoverable_fraction=(.6-ba)/gain)
print(json.dumps(out,sort_keys=True,indent=2))
