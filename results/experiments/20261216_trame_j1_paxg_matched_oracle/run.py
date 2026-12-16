import contextlib, io, json, runpy, sys, pathlib, hashlib
import numpy as np
prior_script=pathlib.Path(sys.argv.pop(1))
assert hashlib.sha256(prior_script.read_bytes()).hexdigest()=='f687b1f5101ff9258d8705c74cb82ee6bc874dd2b16e900a54ce1250c3b6cb43'
with contextlib.redirect_stdout(io.StringIO()):
    D=runpy.run_path(str(prior_script))
pred=D['pred']; t=D['t']; y=D['y']; prior=D['prior']; oracle=D['oracle']; ok=D['ok']
use=t>=D['stamp']('2021-01-01'); t=t[use]; y=y[use]; oracle=oracle[use]; ok=ok[use]
base=D['base'][use]>prior[use]
month=t.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(ok&(month==m)&(base==s)) for m in np.unique(month) for s in (False,True)]
groups=[i for i in groups if len(i)]
assert len(y)==365 and sum(map(len,groups))==351
w=np.where(y,.5/sum(y),.5/sum(~y))
def metric(f):
    right=(base^f)==y; new=right&~oracle
    return np.array([w@right,int(new.sum()),w@(oracle|right)])
info={}
for name in ['fresh','lag','calendar']:
    flips=(pred[name][0][use]>prior[use])!=base; assert not flips[~ok].any()
    A=metric(flips); rnd=np.random.default_rng(5014)
    B=[]
    for _ in range(2048):
        other=np.zeros_like(flips)
        for i in groups:
            other[i]=np.roll(flips[i],rnd.integers(len(i)))
        B.append(metric(other))
    B=np.stack(B)
    info[name]={'actual':A.tolist(),'rotations_better_or_equal':np.sum(B+1e-14>=A,axis=0).tolist(),
                'percent_at_least':(100*np.mean(B+1e-14>=A,axis=0)).tolist(),
                'q05_q50_q95':np.quantile(B,[.05,.5,.95],axis=0).tolist(),'flips':int(flips.sum())}
print(json.dumps({'metric_columns':['balanced_accuracy','exclusive_repairs','extended_oracle'],
                  'valid_origins':int(ok.sum()),'groups':len(groups),'n':len(y),'results':info},sort_keys=True,indent=2))
