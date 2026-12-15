from pathlib import Path
import numpy as np
from hashlib import sha256
import sys,json,itertools
H=3600
B=np.array([0,1,2,4,8,16,32,64])
def read(name,sha):
    p=Path(sys.argv[1])/name/'private_predictions.npz'
    assert sha256(p.read_bytes()).hexdigest()==sha
    with np.load(p) as x:
        return dict(x)
def solve(d,k):
    if not len(d):
        return np.zeros(k+1)
    a=np.zeros(k+1)
    b=a+d[0]
    for v in d[1:]:
        c=a.copy()
        e=b+v
        c[1:]=np.maximum(c[1:],b[:-1])
        e[1:]=np.maximum(e[1:],a[:-1]+v)
        a,b=c,e
    return np.maximum(a,b)
def self_test():
    for d in itertools.product([-2,1],repeat=5):
        ex=np.full(7,-np.inf)
        for bits in itertools.product([0,1],repeat=len(d)):
            k=sum(a!=b for a,b in zip(bits,bits[1:]))
            ex[k]=max(ex[k],sum(i*j for i,j in zip(d,bits)))
        np.testing.assert_array_equal(solve(d,6),np.maximum.accumulate(ex))
def run():
    a=read('exotic54','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
    b=read('exotic115','a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01')
    for k in ('t','y','prior','cut'): np.testing.assert_array_equal(a[k],b[k])
    t=a['t'];origin=t-H
    assert len(t)==43800 and np.all(t%H==0) and np.all(np.diff(t)>0) and t.max()<1640995200
    Y=a['y'];p=a['prior'];u=a['cut']>p;v=b['min5']>p
    assert np.isfinite(np.array([p,a['cut'],b['min5']])).all()
    rng=np.random.default_rng(20261215)
    out={}
    for yr in (2020,2021):
        m=origin.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
        y=Y[m];base=u[m];alt=v[m];w=np.where(y,.5/sum(y),.5/sum(~y))
        base_ba=w@(base==y)
        dx=base!=alt
        cls=y[dx]; win=(alt==y)[dx]; wd=w[dx]
        d=wd*np.where(win,1,-1)
        raw=solve(d,64)[B]
        np.testing.assert_allclose(base_ba+raw[0],max(base_ba,w@(alt==y)),atol=1e-12)
        sign_changes=int(np.count_nonzero(win[1:]!=win[:-1]))
        wit=[]
        for _ in range(32):
            z=win.copy()
            for group in (cls,~cls):
                z[group]=rng.permutation(win[group])
            np.testing.assert_allclose(sum(wd[z]),sum(wd[win]),atol=1e-12)
            wit.append(solve(wd*np.where(z,1,-1),64)[B])
        out[yr]=dict(n=int(len(y)),disagreements=int(sum(dx)),cut_ba=float(base_ba),alt_ba=float(w@(alt==y)),
                     budgets=B.tolist(),oracle_ba=(base_ba+raw).tolist(),oracle_free_ba=float(base_ba+d[win].sum()),
                     min_changes_full=sign_changes,null_ba=(base_ba+np.quantile(wit,[.05,.5,.95],axis=0)).tolist())
    print(json.dumps(out,indent=2))
if __name__=='__main__':
    self_test()
    run()
