import numpy as np
from itertools import product, permutations

def decomposition(p,t,group,threshold=.5):
    p=np.asarray(p);t=np.asarray(t);group=np.asarray(group,dtype=bool)
    assert p.ndim==2 and t.shape==(len(p),) and group.shape==(p.shape[1],)
    assert np.all(np.isfinite(p)) and (p>=0).all() and np.allclose(p.sum(1),1)
    true_prob=p[np.arange(len(t)),t]
    assert (true_prob>0).all()
    up=p[:,group].sum(1);true_class=group[t]
    true_marginal=np.where(true_class,up,1-up)
    joint=-np.log2(true_prob);sign=-np.log2(true_marginal)
    aux=-np.log2(true_prob/true_marginal)
    assert np.max(abs(joint-sign-aux))<1e-12
    hit=(up>threshold)==true_class
    return np.array([joint.mean(),sign.mean(),aux.mean(),(p.argmax(1)==t).mean(),
                     (hit[true_class].mean()+hit[~true_class].mean())/2])
G=np.array([0,0,1,1],bool); T=np.repeat(np.arange(4),4)
def model(v,w):
    out=[]
    for t,i in product(range(4),range(4)):
        row=np.zeros(4);row[t]=v*w;row[t^1]=v*(1-w)
        row[t^2]=(1-v)*(.8 if i<2 else .2)
        row[t^3]=1-row.sum()
        out.append(row)
    return np.array(out)
for v,w in ((.60,.50),(.49,.95)):
    p=model(v,w);a=decomposition(p,T,G)
    for indices0 in permutations(range(4)):
        inds=np.array(indices0); rev=np.argsort(inds)
        pp=p[:,inds]
        # Ties in token argmax are outside this fixture.
        np.testing.assert_allclose(decomposition(pp,rev[T],G[inds]),a,atol=1e-14)
    print(v,w,a.tolist())
assert decomposition(model(.6,.5),T,G)[3]==0
assert decomposition(model(.6,.5),T,G)[4]==1
assert decomposition(model(.49,.95),T,G)[3]==1
assert decomposition(model(.49,.95),T,G)[4]==0
