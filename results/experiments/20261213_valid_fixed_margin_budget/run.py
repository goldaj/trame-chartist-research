import json
from hashlib import sha256
from pathlib import Path
import numpy as np
pa=Path('tmp-h1-cut-pre2017/a.npz')
pb=Path('exotic719/a/private_predictions.npz')
assert sha256(pb.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(pa) as z:
    hw=sha256()
    for k in ('t','y','prior','cut'):
        hw.update(k.encode());hw.update(z[k].tobytes())
    assert hw.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    t,y,p,c=(z[k] for k in ('t','y','prior','cut'))
assert len(t)==25391 and t.max()<int(np.datetime64('2017','s').astype(int)) and np.all(np.diff(t)>0)
y=y.astype(bool)
with np.load(pb) as z:
    _,a,b=np.intersect1d(t,z['t_train'],return_indices=True)
    assert np.array_equal(a,np.arange(len(t))) and np.array_equal(y,z['y_train'][b])
    q,r=z['prior_train'][b],z['ranks'][b]
cut=c>p; ranks=r>q
weak=np.abs(c-p)<=.01
strong=np.abs(r-q)>=.02
def ba(pred):
    return float((pred[y].mean()+(~pred[~y]).mean())/2)
out={}
for name,gate in {'CUTweak':weak,'RANKSstrong':strong,'both':weak&strong}.items():
    choices=gate&(ranks!=cut)
    raw=np.where(gate,y,cut)
    menu=np.where(choices,y,cut)
    actual=np.where(choices,ranks,cut)
    assert ba(actual)<=ba(menu)<=ba(raw)
    out[name]=dict(observed=ba(actual), menu=ba(menu), unlimited=ba(raw),
        eligible=int(gate.sum()),disputes=int(choices.sum()),
        errors_by_class=[int((z&(y==k)&(y!=cut)).sum()) for z in (gate, choices) for k in (0,1)])
print(json.dumps(dict(base=ba(cut), n=len(y), result=out),sort_keys=True))
