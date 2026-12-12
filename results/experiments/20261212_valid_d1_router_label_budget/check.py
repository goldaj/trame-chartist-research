import json
from hashlib import sha256
from pathlib import Path
import numpy as np
p=Path("../tmp-d1-preq-router/private.npz")
assert sha256(p.read_bytes()).hexdigest()=="7b2d8d8bf1d4c45fe78a20b2fc875bd4caf32e1a583f47c9aef257f0e1270155"
with np.load(p,allow_pickle=False) as f:
    o,t,y,q,pri,Q,m,h,j,g,avg=f['origin'],f['t'],f['y'],f['base'],f['pri'],f['candidates'],f['fold_start'],f['encoded_ids'],f['fit_max_target'],f['feat_last'],f['available']
D=86400
assert len(o)==1826 and len(np.unique(o))==1826 and (np.diff(t)>0).all() and (t==o+D).all() and t.max()<1640995200
assert (o%D==0).all() and (g==o-3600).all() and (avg==o).all() and (j<m-20*D).all()
assert np.array_equal(m,o.astype("datetime64[s]").astype("datetime64[M]").astype("datetime64[s]").astype("int64"))
assert h.shape==(61,3) and np.isfinite(Q).all() and ((0<=Q)&(Q<=1)).all()
assert sha256("".join(h.ravel()).encode()).hexdigest()=="9c8168205bb194ffdd60019887385245faf84402b1d1b46e5bf94fa7df7ba7c8"
b=(q>pri)==y
flip=((Q>pri)!=(q>pri)).any(0);repair=flip&~b;harm=flip&b
def counts(z,score):
    i=np.searchsorted(t,score-20*D,side="left")
    return np.r_[0,np.cumsum(z)][i]
x=counts(repair,o);u=counts(harm,o)
assert (np.diff(x)>=0).all() and (np.diff(u)>=0).all()
v=o[600]
assert counts(repair,np.array([v]))[0]==int(sum(repair&(t<v-20*D)))
w=np.where(y,.5/sum(y),.5/sum(~y)); score=lambda z:float(w@z)
opts={}
for k in (20,30,50):
    m=(x>=k)&(u>=k)
    first=str(np.datetime64(int(o[m][0]),"s"))[:10] if m.any() else None
    opts[k]=[first,int(sum(m)),int(sum(flip&m)),int(sum(repair&m)),score(b|(repair&m))]
print(json.dumps(dict(n=len(o),repair=int(sum(repair)),harm=int(sum(harm)),max_prior=[int(x[-1]),int(u[-1])],opts=opts)))
