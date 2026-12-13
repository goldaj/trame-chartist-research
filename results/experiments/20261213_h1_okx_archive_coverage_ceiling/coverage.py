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
before=(origin-1).astype('datetime64[s]')
days=before.astype('datetime64[D]');months=days.astype('datetime64[M]')
bit=(days>=np.datetime64('2021-07-01'))&(days==months.astype('datetime64[D]'))
assert bit.sum()==144 and (bit&~ok).sum()==72
okx=origin>=epoch('2021-09-01')+2*H
groups={'OKX':okx,'BitMEX':bit,'overlap':okx&bit,'union':okx|bit,'bit_outside_okx':bit&~okx}
out={}
for n,g in groups.items():
    e=g&~ok
    out[n]=dict(n=int(g.sum()),c0=int((e&~y).sum()),c1=int((e&y).sum()),
                oracle_pct=100*float(w@(ok|g)))
print(json.dumps(out,indent=2))
