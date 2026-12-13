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
def stats(pred,mask):
    h=y & mask; l=~y & mask
    ba=(pred[h].mean()+(~pred[l]).mean())/2
    delta=(pred==y).astype(int)-(cut==y).astype(int)
    return dict(n=int(mask.sum()),ba=float(ba), repairs_h=int(sum(delta[h]==1)),repairs_l=int(sum(delta[l]==1)),harms_h=int(sum(delta[h]==-1)),harms_l=int(sum(delta[l]==-1)))
years=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
data={}
for name,pred in {'CUT':cut,'RANKS':ranks,'CUTweak':np.where(weak,ranks,cut),'RANKSstrong':np.where(strong,ranks,cut),'both':np.where(weak&strong,ranks,cut)}.items():
    data[name]={'all':stats(pred,np.ones(len(y),bool)),**{str(i):stats(pred,years==i) for i in np.unique(years)}}
print(json.dumps(data,sort_keys=True))
