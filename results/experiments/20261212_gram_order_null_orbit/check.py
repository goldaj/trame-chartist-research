import json
from itertools import product,permutations
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

words=np.array(list(product(range(3),repeat=4)))
perm=np.array(list(permutations(range(4))))
X=np.eye(3)[words].reshape(81,12)
xr=np.roll(X.reshape(81,4,3),1,axis=1).reshape(81,12)
orb=np.eye(3)[words[:,perm]].reshape(81,24,12)
freq=np.eye(3)[words].sum(1)/4
np.testing.assert_array_equal(orb.mean(1),np.tile(freq,(1,4)))
np.testing.assert_array_equal(orb.reshape(81,24,4,3).sum(2),np.repeat((freq*4)[:,None,:],24,axis=1))
def model(x,y,weight=None):
    sc=StandardScaler().fit(x,sample_weight=weight)
    lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),y,sample_weight=weight)
    return lambda v:lr.predict_proba(sc.transform(v))[:,1]
def metrics(p,y):
    # The corpus known prior avoids different baselines for the unbalanced fixtures.
    hit=(p>y.mean())==y
    return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
def diag(p):
    z={}
    for i,w in enumerate(words):
        z.setdefault(tuple(sorted(w)),[]).append(p[i])
    return max(max(v)-min(v) for v in z.values())
out={}
for name,y in (("ordered",words[:,-1]==2),("counts",(words==2).sum(1)>=2)):
    a=model(X,y)(X)
    b=model(xr,y)(xr)
    f=orb.mean(1)
    c=model(f,y)(f)
    Z=orb.reshape(-1,12)
    d=model(Z,np.repeat(y,24),np.full(len(Z),1/24))(Z).reshape(81,24).mean(1)
    assert np.max(abs(a-b))<1e-10
    assert max(diag(c),diag(d))<1e-12
    out[name]={k:metrics(p,y)+(diag(p),) for k,p in zip(("real","rotate","hist","orbit"),(a,b,c,d))}
    out[name]["real_rotation_max_abs"]=float(np.max(abs(a-b)))
print(json.dumps(out))
