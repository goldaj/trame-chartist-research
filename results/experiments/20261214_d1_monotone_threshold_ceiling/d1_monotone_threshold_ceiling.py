import numpy as np,hashlib,json
from pathlib import Path

def top(p,y,w):
    i=np.argsort(p,kind='stable')
    # Begin with all strictly above a threshold below the minimum, then
    # move tied scores into the negative class together.
    v=np.where(y[i],-w[i],w[i])
    end=np.r_[p[i][:-1]!=p[i][1:],True]
    return w[y].sum()+max(0.,np.cumsum(v)[end].max())

def run(f):
    assert top(np.array([1.,1.]),np.array([False,True]),np.array([.5,.5]))==.5
    assert top(np.array([0.,1.]),np.array([False,True]),np.array([.5,.5]))==1.
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f) as D:
        t=D['t'].astype('int64')-86400;p=D['additive'];q=D['prior'];y=D['y'].astype(bool)
    assert len(t)==1826 and (t%86400==0).all() and (np.diff(t)==86400).all() and t.max()<1640995200
    groups=[np.flatnonzero(t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==year) for year in range(2017,2022)]
    def bound(s,label):
        w=.5/np.bincount(label.astype(int))[label.astype(int)]
        return [top(s,label,w),sum(top(s[i],label[i],w[i]) for i in groups)]
    rng=np.random.default_rng(20261214)
    out={}
    for name,s in [('raw',p),('margin',p-q)]:
        fixed=bound(s,y)
        null=[]
        for _ in range(256):
            z=y.copy()
            for i in groups:z[i]=np.roll(y[i],7*rng.integers(1,(len(i)-1)//7+1))
            null.append(bound(s,z))
        out[name]=dict(global_oracle=float(fixed[0]),annual_oracle=float(fixed[1]),null_quantiles=np.quantile(null,[.025,.5,.975],axis=0).tolist())
    out['n']=len(y);out['twin']=float((.5/np.bincount(y.astype(int))[y.astype(int)])[((p-q)>0)==y].sum())
    return out
if __name__=='__main__':print(json.dumps(run('daily39/private_predictions.npz'),indent=2))
