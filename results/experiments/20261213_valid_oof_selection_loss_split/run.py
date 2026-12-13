from pathlib import Path
from hashlib import sha256
import json
import numpy as np
f=Path('exotic719/a/private_predictions.npz')
assert sha256(f.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(f) as z:
    t,y,s=(z[k] for k in ('t_train','y_train','prior_train'))
    model={k:z[k] for k in ('ranks','block','typed','volume')}
b=int(np.datetime64('2015','s').astype(int))
assert len(t)==34320 and np.all(np.diff(t)==3600) and np.datetime64(int(t[-1]),'s')<np.datetime64('2017')
tr=t<b-20*3600; ev=t>=b
year=t.astype('datetime64[s]').astype('datetime64[Y]')
def loss(m,p):
    z=np.clip(p[m],1e-6,1-1e-6)
    return -np.mean(np.log(np.where(y[m],z,1-z)))
def ba(m,p):
    a=p[m]>s[m]; yy=y[m]
    return np.mean([np.mean(a[yy==k]==yy[yy==k]) for k in (0,1)])*100
ordered=lambda m:dict(ba=sorted(model,key=lambda n:(-ba(m,model[n]),n)),
    logloss=sorted(model,key=lambda n:(loss(m,model[n]),n)))
a=ordered(tr); k,l=a['ba'][0],a['logloss'][0]
yr=t[ev].astype('datetime64[s]').astype('datetime64[M]')
_,g=np.unique(yr,return_inverse=True)
rng=np.random.default_rng(20261213)
inds=rng.integers(g.max()+1,size=(2000,g.max()+1))
good=((model[k][ev]>s[ev])==y[ev]).astype(int)-((model[l][ev]>s[ev])==y[ev]).astype(int)
den=np.array([np.bincount(g,weights=y[ev]==i)[inds].sum(axis=1) for i in (0,1)])
num=np.array([np.bincount(g,weights=good*(y[ev]==i))[inds].sum(axis=1) for i in (0,1)])
rank_k={n:i for i,n in enumerate(a['ba'])}
ranks=[rank_k[n] for n in a['logloss']]
opposed=sum(u>v for i,u in enumerate(ranks) for v in ranks[i+1:])
print(json.dumps(dict(old=int(tr.sum()),embargo=int((~(tr|ev)).sum()),eval=int(ev.sum()),
  selection=a,test_order=ordered(ev),pairwise_opposed=opposed,
  stats={n:dict(old_ba=ba(tr,p),old_ll=loss(tr,p),new_ba=ba(ev,p),new_ll=loss(ev,p),
  yearly_ba=[ba(year==yy,p) for yy in np.unique(year[ev])]) for n,p in model.items()},
  ci95_ba_point=np.quantile((100*num/den).mean(0),[.025,.975]).tolist()),sort_keys=True))
