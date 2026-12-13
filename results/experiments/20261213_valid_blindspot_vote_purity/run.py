import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.blindspotledger_h1_763 import old,NEW
stats=json.loads(Path('exotic763/a/metrics.json').read_text())
ref=None; vv=[]
for name,idx in {**old,**NEW}.items():
    f=Path(f'exotic{idx}/a/private_predictions.npz')
    assert sha256(f.read_bytes()).hexdigest()==stats['archive_sha256'][name]
    with np.load(f) as z:
        a=[z[k] for k in ('t','y','prior','base')]; x=z['cross']
    if ref is None:ref=a
    assert all(np.array_equal(k,v) for k,v in zip(ref,a))
    vv.append(x>a[2])
t,y,p,q=ref;y=y.astype(bool);b=q>p;err=b!=y
assert t.max()<int(np.datetime64('2022','s').astype(int))
assert len(t)==43800 and (np.diff(t)>0).all()
d=(np.array(vv)!=b).sum(0)
year=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
month=t.astype('datetime64[s]').astype('datetime64[M]')
groups={name:(d>=l)&(d<=h) for name,l,h in [('zero',0,0),('one',1,1),('23',2,3),('45',4,5),('major',6,11)]}
assert np.all(np.sum(list(groups.values()),axis=0)==1)
def diag(i,mask):
    yy=y[i]; e=err[i];a=mask[i]
    w=np.where(yy,.5/yy.sum(),.5/(~yy).sum())
    if mask is groups['zero']:
        return dict(votes=int(a.sum()),locked_errors=int((e&a).sum()),repairs=0,harms=0,purity=None,delta=0,ceiling_gain=0)
    gp=w[e&a].sum();gd=w[(~e)&a].sum()
    return dict(votes=int(a.sum()),repairs=int((e&a).sum()),harms=int(((~e)&a).sum()),purity=gp/(gp+gd) if gp+gd else None,delta=gp-gd,ceiling_gain=gp)
ids=np.arange(len(t));w=np.where(y,.5/y.sum(),.5/(~y).sum());base=w[~err].sum()
assert abs(base-stats['actual']['scores']['base']['ba'])<1e-12
assert abs(base+w[err&(d>0)].sum()-stats['new_ceiling'])<1e-12
assert abs(base+diag(ids,groups['major'])['delta']-stats['majority'])<1e-12
out={name:diag(ids,m) for name,m in groups.items()}
for name,idx in {'2017_18':ids[year<=2018],'2019_21':ids[year>=2019],**{str(k):ids[year==k] for k in np.unique(year)}}.items():
    out[name]={n:diag(idx,m) for n,m in groups.items()}
months=[ids[month==m] for m in np.unique(month)]
rng=np.random.default_rng(20261213);diff=[]
for _ in range(1500):
    idx=np.concatenate([months[k] for k in rng.integers(len(months),size=len(months))])
    diff.append([diag(idx,m)['delta'] for m in groups.values()])
out['ci_by_band']=dict(zip(groups,np.quantile(diff,[.025,.975],axis=0).T.tolist()))
out['source_sha256']=stats['archive_sha256'];out['cut']=base
print(json.dumps(out,indent=2))
