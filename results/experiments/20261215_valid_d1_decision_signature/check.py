from pathlib import Path
from hashlib import sha256
import sys,json
import numpy as np
p=Path(sys.argv[1])
assert sha256(p.read_bytes()).hexdigest()=="7b2d8d8bf1d4c45fe78a20b2fc875bd4caf32e1a583f47c9aef257f0e1270155"
with np.load(p) as f:
    o,t,y,base,pri,q,ft,fa,ff,fd=(f[k] for k in ('origin','t','y','base','pri','candidates','feat_last','available','fit_last_resolved','fold_start'))
D=86400
assert np.all(t==o+D) and t.max()<1640995200 and np.all(t%D==0) and np.all(np.diff(o)>0)
assert np.all(ft<o) and np.all(fa<=o) and np.all((fd==0)|((fd<=o)&(ff<fd-20*D)))
pred=base>pri
bit=(q>pri)!=pred
dx=bit.any(0)
keys=[pred.astype(int),pred.astype(int)*4+bit.sum(0),pred.astype(int)*8+np.array([1,2,4])@bit]
yr=o.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
assert yr.max()==2021
train=(yr>=2017)&(t<int(np.datetime64("2020-01-01","s").astype(int)))
def weighted(Y):
    return np.where(Y,.5/sum(Y),.5/sum(~Y))
def routed(Y):
    h=pred==Y; d=np.where(h,-1,1)
    w=weighted(Y[train])
    outputs=[np.zeros(len(Y),dtype=bool)]
    support=[]
    for k in keys:
        flip=outputs[-1].copy()
        n_support=np.zeros(len(Y),dtype=bool)
        for label in np.unique(k[train&dx]):
            m=(k==label)&dx
            if (m&train).sum()<12:continue
            n_support|=m
            flip[m]=sum((w*d[train])[m[train]])>0
        outputs.append(flip)
        support.append(n_support)
    return outputs[1:],support
arms,sp=routed(y)
np.testing.assert_array_equal(arms,routed(np.where(train,y,~y))[0])
rng=np.random.default_rng(20261215)
out=dict(train=int(train.sum()), train_disag=int((train&dx).sum()))
for j in (2020,2021):
    m=yr==j; Y=y[m]; h=(pred==y)[m];w=weighted(Y)
    d=np.where(h,-1,1)
    base_ba=float(w@h)
    _,g=np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    b=rng.integers(g.max()+1,size=(4096,g.max()+1))
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[b].sum(1)
    r=dict(n=int(m.sum()), n_disag=int(dx[m].sum()), twin=base_ba,oracle=float(w@(h|dx[m])))
    for nm,flip,s,k in zip(['sign','count','mask'],arms,sp,keys):
        a=flip[m];diff=a*d
        num=np.stack([np.bincount(g,weights=Y*diff),np.bincount(g,weights=~Y*diff)],axis=1)[b].sum(1)
        best=sum(max(0,float((w*d)[dx[m]&(k[m]==k0)].sum())) for k0 in np.unique(k[m]))
        r[nm]=dict(score=float(w@(h^a)),ic_pp=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist(),
                   repairs=int((a&~h).sum()),harms=int((a&h).sum()),supported=int(s[m].sum()),
                   oracle_const=base_ba+best)
    out[j]=r
print(json.dumps(out,indent=2))
